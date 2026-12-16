from __future__ import annotations

import room as room_mod
import blink
import nights



class GameFlowMixin:
    """Логика прохождения: главы, этапы, действия, диалоги и память."""

    def current_stage(self):
            if not self.night_data:
                return {}
            stages = self.night_data.get("stages", [])
            if self.stage_idx >= len(stages):
                return {}
            return stages[self.stage_idx]

    def current_phase(self):
            return self.current_stage().get("phase", "white")

    def _enter_stage(self, idx):
            self.stage_idx = idx
            stage = self.current_stage()
            for a in stage.get("enter_actions", []):
                self.run_action(a)

    def _advance_stage(self):
            stages = self.night_data.get("stages", [])
            nxt = self.stage_idx + 1
            if nxt >= len(stages):
                self.enter_sleep()
                return
            self._enter_stage(nxt)
            self.blink_timer = blink.BlinkTimer()

    def run_action(self, action):
            if not isinstance(action, str):
                return
            if action.startswith("once:"):
                parts = action.split(":", 2)
                flag_name = parts[1]
                real_action = parts[2]
                if not self.flags.get(flag_name):
                    self.run_action(real_action)
                    self.flags[flag_name] = True
                return
            if action == "sleep":
                self.enter_sleep()
                return
            if action == "queue_erase":
                self._pending_erase = True
                return
            if action.startswith("flag:"):
                self._apply_flag(action[5:])
                return
            if action.startswith("add_fragment:"):
                parts = action.split(":", 2)
                fid = parts[1]
                name = parts[2] if len(parts) > 2 else fid
                self._add_fragment(fid, name)
                return
            if action.startswith("remove_fragment:"):
                fid = action.split(":", 1)[1]
                self.mem.remove(fid)
                return
            if action.startswith("start_dialogue:"):
                did = action.split(":", 1)[1]
                if self.state == "DIALOGUE":
                    self._pending_dialogue = did
                else:
                    self.start_dialogue(did)
                return
            if action.startswith("jump:"):
                nid = action[5:]
                if nid not in nights.NIGHTS:
                    print(f"[jump] Ночь '{nid}' не найдена")
                    return
                self.night_id = nid
                self.persist(0)
                self.night_data = None
                self.night_id = None
                self.start_night(nid, 0)
                return

    def _apply_flag(self, token):
            if "=" in token:
                name, val = token.split("=", 1)
                self.flags[name] = (val.lower() == "true")
                return
            if "+" in token:
                name, delta = token.rsplit("+", 1)
                try:
                    d = int(delta)
                except ValueError:
                    d = 1
                cur = self.flags.get(name, 0)
                if not isinstance(cur, (int, float)):
                    cur = 0
                self.flags[name] = cur + d
                return
            if "-" in token:
                name, delta = token.rsplit("-", 1)
                try:
                    d = int(delta)
                except ValueError:
                    d = 1
                cur = self.flags.get(name, 0)
                if not isinstance(cur, (int, float)):
                    cur = 0
                self.flags[name] = cur - d
                return
            self.flags[token] = True

    def _add_fragment(self, fid, name):
            res = self.mem.add(fid, name)
            if res is None or res == "already":
                return
            self._memory_ctx = {"kind": "overflow", "new_id": fid, "new_name": name}
            self.state_before_memory = self.state
            self.state = "MEMORY"

    def start_dialogue(self, did):
            if not self.night_data:
                return
            d = self.night_data.get("dialogues", {}).get(did)
            if not d:
                return
            if self.state != "DIALOGUE":
                self.state_before_dialogue = self.state
            self.state = "DIALOGUE"
            self._current_dialogue_id = did
            self._dialogue_nodes = d.get("nodes", [])
            self._node_idx = 0
            self._enter_node()

    def _enter_node(self):
            if self._node_idx >= len(self._dialogue_nodes):
                self._end_dialogue(None)
                return
            node = self._dialogue_nodes[self._node_idx]
            for a in node.get("actions", []):
                self.run_action(a)
            choices = node.get("choices")
            if choices:
                self.dialog.start_choices(
                    node.get("text", ""), node.get("speaker"), choices
                )
            else:
                self.dialog.start_text(node.get("text", ""), node.get("speaker"))

    def _end_dialogue(self, node):
            if node:
                for a in node.get("exit_actions", []):
                    self.run_action(a)
            self.dialog.reset()
            if self._pending_dialogue:
                d = self._pending_dialogue
                self._pending_dialogue = None
                self.start_dialogue(d)
                return
            if self._pending_erase:
                self._pending_erase = False
                if self.state == "DIALOGUE":
                    self.state = self.state_before_dialogue
                self._open_erase_menu()
                return
            if self.state == "DIALOGUE":
                self.state = self.state_before_dialogue

    def _handle_dialogue_click(self, pos):
            mx = int((pos[0] - self.offset_x) / self.scale)
            my = int((pos[1] - self.offset_y) / self.scale)
            result = self.dialog.handle_click((mx, my))
            if result is None:
                return
            node = (
                self._dialogue_nodes[self._node_idx]
                if self._node_idx < len(self._dialogue_nodes)
                else None
            )
            if result == -1:
                if node and node.get("end"):
                    self._end_dialogue(node)
                else:
                    self._node_idx = (
                        node.get("next", self._node_idx + 1)
                        if node else self._node_idx + 1
                    )
                    self._enter_node()
            else:
                choice = node["choices"][result]
                for a in choice.get("actions", []):
                    self.run_action(a)
                if choice.get("next") is not None:
                    self._node_idx = choice["next"]
                    self._enter_node()
                else:
                    self._end_dialogue(node)

    def _open_erase_menu(self):
            self._memory_ctx = {
                "kind": "erase", "new_id": "calm", "new_name": "Спокойствие"
            }
            self.state_before_memory = self.state
            self.state = "MEMORY"

    def _resolve_memory(self, index):
            if not self._memory_ctx:
                return
            ctx = self._memory_ctx
            if 0 <= index < len(self.mem.items):
                removed = self.mem.items[index]
                self.mem.remove(removed["id"])
                self.mem.force_add(ctx["new_id"], ctx["new_name"])
                if ctx["kind"] == "erase":
                    cur = self.flags.get("whiteTrust", 0)
                    self.flags["whiteTrust"] = (
                        (cur if isinstance(cur, (int, float)) else 0) + 1
                    )
            self._memory_ctx = None
            self.state = self.state_before_memory

    def enter_sleep(self):
            self.dialog.reset()
            dream = (self.night_data or {}).get("dream", {})
            self.dream_screens = dream.get("screens", [])
            self.dream_idx = 0
            if not self.dream_screens:
                self._finish_dream()
                return
            self.state = "SLEEP"

    def _finish_dream(self):
            if self.night_id:
                completed = self.save_data.get("completed_nights", [])
                if self.night_id not in completed:
                    completed.append(self.night_id)
                self.save_data["completed_nights"] = completed

            nxt = nights.get_next_night(self.night_id)
            if nxt:
                self.night_id = nxt
                self.persist(0)
                self.night_data = None
                self.night_id = None
                self.start_night(nxt, 0)
            else:
                self.persist(0)
                self.state = "END"

    def _handle_sleep_click(self, pos):
            if self.dream_idx >= len(self.dream_screens):
                self._finish_dream()
                return
            self.dream_idx += 1
            if self.dream_idx >= len(self.dream_screens):
                self._finish_dream()

    def _handle_intro_click(self, pos):
            self.intro_idx += 1
            if self.intro_idx >= len(self.intro_screens):
                self.intro_screens = []
                self.intro_idx = 0
                self.state = "ROOM"
                self._enter_stage(0)

    def _handle_room_click(self, pos):
            mx = int((pos[0] - self.offset_x) / self.scale)
            my = int((pos[1] - self.offset_y) / self.scale)
            print(f"КЛИК: X={mx}, Y={my} state={self.state} phase={self.current_phase()}")

            if self.calibrating:
                if self.calib_start is None:
                    self.calib_start = (mx, my)
                    print(f"\n[КАЛИБРОВКА] Левый верхний: X={mx}, Y={my}")
                else:
                    self.calib_end = (mx, my)
                    x1, y1 = self.calib_start
                    x2, y2 = self.calib_end
                    print(f'"rect": ({min(x1,x2)}, {min(y1,y2)}, {abs(x2-x1)}, {abs(y2-y1)})')
                    self.calib_start = None
                    self.calib_end = None
                return

            if not self.night_data:
                return
            phase = self.current_phase()
            item = room_mod.find_clicked(
                self.night_data.get("items", []), (mx, my), phase, self.flags
            )
            print(f"  → item={item['id'] if item else 'НЕ НАЙДЕН'}")
            if not item:
                return
            self._click_item(item)

    def _click_item(self, item):
            item_id = item["id"]
            self.seen[item_id] = True
            if item.get("pulse_on_click"):
                self._item_anim[item_id] = {"pulse_start": self.t}

            if item.get("note_clicks"):
                clicks = self._item_anim.get(item_id, {}).get("clicks", 0) + 1
                self._item_anim.setdefault(item_id, {})["clicks"] = clicks
                if clicks == 1:
                    self._show_text_only("Не верь Белому. Он не медсестра.")
                else:
                    self._show_text_only("...")
                    self.flags["night1_note_gone"] = True
                    self.flags["night1_black_done"] = True
                return

            if item.get("dialogue"):
                self.start_dialogue(item["dialogue"])
                return
            text = item.get("text", "")
            for a in item.get("on_click", []) or []:
                self.run_action(a)
            if item.get("fragment"):
                fid = item["fragment"]
                name = item.get("fragment_name", fid)
                if not (not item.get("repeatable", True) and self.mem.has(fid)):
                    self._add_fragment(fid, name)
            if text and self.state == "ROOM":
                self._show_text_only(text)

    def _show_text_only(self, text):
            self.state_before_dialogue = "ROOM"
            self.state = "DIALOGUE"
            self._current_dialogue_id = "_simple"
            self._dialogue_nodes = [{"text": text, "end": True}]
            self._node_idx = 0
            self._enter_node()
