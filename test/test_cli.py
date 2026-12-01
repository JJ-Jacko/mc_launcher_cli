import subprocess
from typing import List
from typing import Tuple
from unittest import TestCase

from mc_launcher_cli import context


helping_message_global_help = "show this help message and exit"
sections_target = ("Options:", "Commands:", "Actions:", "Arguments:")
sections_java_table_target = ("VERSION", "IMPLEMENTOR", "OS_ARCH", "HOME")
sections_instance_table_target = ("ID", "VERSION", "HOME")


class TestCLI(TestCase):    
    def check_helping_message_common(
            self,
            command_run: List[str],
            line_usage: str,
            line_description: str,
            messages_option: List[str] = None,
            messages_command: List[str] = None,
            messages_action: List[str] = None,
            messages_argument: List[str] = None
    ):
        # Execute command and gather information
        res = subprocess.run(
            command_run,
            capture_output=True,
            text=True,
        )

        # Check exit code
        self.assertEqual(res.returncode, 0)

        # Check usage message is present
        self.assertIn(line_usage, res.stdout)

        # Check description is present
        self.assertIn(line_description, res.stdout)

        # Check expected section headings are present
        if messages_option:
            self.assertIn("Options:", res.stdout)
        if messages_command:
            self.assertIn("Commands:", res.stdout)
        if messages_action:
            self.assertIn("Actions:", res.stdout)
        if messages_argument:
            self.assertIn("Arguments:", res.stdout)

        # Check section heading order
        sections_present = [section for section in sections_target if section in res.stdout]
        for previous, current in zip(sections_present[:-1], sections_present[1:]):
            self.assertLess(
                res.stdout.index(previous),
                res.stdout.index(current),
                f"`{previous}` should appear before `{current}`",
            )

        # Check expected content in each help section
        if messages_option:
            for msg_option in messages_option:
                self.assertIn(msg_option, res.stdout)
        if messages_command:
            for msg_command in messages_command:
                self.assertIn(msg_command, res.stdout)
        if messages_action:
            for msg_action in messages_action:
                self.assertIn(msg_action, res.stdout)
        if messages_argument:
            for msg_argument in messages_argument:
                self.assertIn(msg_argument, res.stdout)
    
    def test_helping_message_root(self):
        self.check_helping_message_common(
            command_run=["mcl", "-h"],
            line_usage="Usage: mcl [OPTIONS] <COMMAND>",
            line_description="The Minecraft launcher based on CLI",
            messages_option=[
                helping_message_global_help,
                "show program's version number and exit"
            ],
            messages_command=[
                "Manage Java runtime",
                "Manage Minecraft instances"
            ]
        )

    def test_helping_message_command_java(self):
        self.check_helping_message_common(
            command_run=["mcl", "java", "-h"],
            line_usage="Usage: mcl java [OPTIONS] <ACTION>",
            line_description="Manage Java runtime",
            messages_option=[helping_message_global_help],
            messages_action=["List Java runtime"]
        )

    def test_helping_message_command_java_action_list(self):
        self.check_helping_message_common(
            command_run=["mcl", "java", "list", "-h"],
            line_usage="Usage: mcl java list [OPTIONS]",
            line_description="List Java runtime",
            messages_option=[helping_message_global_help]
        )

    def test_helping_message_command_instance(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "-h"],
            line_usage="Usage: mcl instance [OPTIONS] <ACTION>",
            line_description="Manage Minecraft instances",
            messages_option=[helping_message_global_help],
            messages_action=[
                "List Minecraft instances",
                "Launch a Minecraft instance",
                "Remove a Minecraft instance",
                "Install a Minecraft version",
            ]
        )

    def test_helping_message_command_instance_action_list(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "list", "-h"],
            line_usage="Usage: mcl instance list [OPTIONS]",
            line_description="List Minecraft instances",
            messages_option=[helping_message_global_help]
        )

    def test_helping_message_command_instance_action_launch(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "launch", "-h"],
            line_usage="Usage: mcl instance launch [OPTIONS] <INSTANCE_ID>",
            line_description="Launch a Minecraft instance",
            messages_option=[helping_message_global_help],
            messages_argument=["Minecraft instance ID"]
        )

    def test_helping_message_command_instance_action_remove(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "remove", "-h"],
            line_usage="Usage: mcl instance remove [OPTIONS] <INSTANCE_ID>",
            line_description="Remove a Minecraft instance",
            messages_option=[helping_message_global_help],
            messages_argument=["Minecraft instance ID"]
        )

    def test_helping_message_command_instance_action_install(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "install", "-h"],
            line_usage="Usage: mcl instance install [OPTIONS] <VERSION_ID>",
            line_description="Install a Minecraft version",
            messages_option=[helping_message_global_help],
            messages_argument=["Minecraft version ID"]
        )

    def test_version_message_root(self):
        res = subprocess.run(
            ["mcl", "-v"],
            capture_output=True,
            text=True,
        )

        self.assertEqual(res.returncode, 0)
        self.assertIn(f"mcl {context.VERSION}", res.stdout)

    def check_print_table_common(
            self,
            command_run: List[str],
            sections_target: Tuple[str, ...]
    ):
        # Execute command and gather information
        res = subprocess.run(
            command_run,
            capture_output=True,
            text=True,
        )

        # Check exit code
        self.assertEqual(res.returncode, 0)

        # Check section heading order
        sections_present = [section for section in sections_target if section in res.stdout]
        for previous, current in zip(sections_present[:-1], sections_present[1:]):
            self.assertLess(
                res.stdout.index(previous),
                res.stdout.index(current),
                f"`{previous}` should appear before `{current}`",
            )
        
    def test_print_table_command_java_action_list(self):
        self.check_print_table_common(
            command_run=["mcl", "java", "list"],
            sections_target=sections_java_table_target
        )

    def test_print_table_command_instance_action_list(self):
        self.check_print_table_common(
            command_run=["mcl", "instance", "list"],
            sections_target=sections_instance_table_target
        )