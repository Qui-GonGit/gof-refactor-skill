# Command — Python skeleton (with undo)
from typing import Any

class Command:
    def execute(self) -> Any: ...
    def undo(self) -> None: ...

class MoveCommand(Command):
    def __init__(self, player, dx, dy):
        self._player = player
        self._dx, self._dy = dx, dy
        self._prev = None

    def execute(self):
        self._prev = (self._player.x, self._player.y)
        self._player.move(self._dx, self._dy)

    def undo(self):
        if self._prev is None:
            return
        self._player.x, self._player.y = self._prev
        self._prev = None

# Invoker keeps a history for undo/redo
class CommandHistory:
    def __init__(self):
        self._done: list[Command] = []

    def run(self, cmd: Command):
        cmd.execute()
        self._done.append(cmd)

    def undo(self):
        if self._done:
            self._done.pop().undo()