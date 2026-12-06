#!/usr/bin/env python3
"""Make unfocused windows translucent in Sway."""
import argparse
import asyncio

from i3ipc.aio import Connection


async def main(focused_opacity: float, inactive_opacity: float) -> None:
    conn = await Connection().connect()

    async def on_window_focus(conn, event):
        focused = event.container
        await focused.command(f"opacity {focused_opacity}")
        tree = await conn.get_tree()
        for window in tree.leaves():
            if window.id != focused.id:
                await window.command(f"opacity {inactive_opacity}")

    conn.on("window::focus", on_window_focus)
    await conn.main()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--focused-opacity", type=float, default=0.9)
    parser.add_argument("--opacity", type=float, default=0.5)
    args = parser.parse_args()
    asyncio.run(main(args.focused_opacity, args.opacity))
