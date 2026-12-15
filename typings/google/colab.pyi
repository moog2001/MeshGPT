from typing import Any

class _Drive:
    def mount(
        self,
        mountpoint: str,
        force_remount: bool = ...,
        timeout_ms: int = ...,
        readonly: bool = ...,
    ) -> None: ...
    def flush_and_unmount(self, timeout_ms: int = ...) -> None: ...

drive: _Drive
files: Any
userdata: Any
