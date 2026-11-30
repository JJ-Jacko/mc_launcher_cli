"""Custom argument parser and help formatting for the CLI."""

import argparse


class CLIHelpFormatter(argparse.HelpFormatter):
    def add_usage(self, usage, actions, groups, prefix=None):
        if prefix is None:
            prefix = "Usage: "
        super().add_usage(usage, actions, groups, prefix)

    def start_section(self, heading):
        headings = {
            "options": "Options",
            "positional arguments": "Arguments",
        }
        super().start_section(headings.get(heading, heading))

    def _format_action(self, action):
        if isinstance(action, argparse._SubParsersAction):
            self._indent()
            try:
                return "".join(
                    self._format_action(subaction)
                    for subaction in action._get_subactions()
                )
            finally:
                self._dedent()
        return super()._format_action(action)


class CLIArgumentParser(argparse.ArgumentParser):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("formatter_class", CLIHelpFormatter)
        super().__init__(*args, **kwargs)
