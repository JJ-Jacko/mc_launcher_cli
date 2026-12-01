import subprocess
from typing import List
from typing import Tuple
from unittest import TestCase

from mc_launcher_cli import context


sections_helping_message_target = ("Options:", "Commands:", "Actions:", "Arguments:")
sections_java_table_target = ("VERSION", "IMPLEMENTOR", "OS_ARCH", "HOME")
sections_instance_table_target = ("ID", "VERSION", "HOME")


class TestCLI(TestCase):   
    def check_section_heading_order(
            self,
            stdout: str,
            sections_target: Tuple[str, ...]
    ):
        sections_present = [section for section in sections_target if section in stdout]

        for previous, current in zip(sections_present[:-1], sections_present[1:]):
            self.assertLess(
                stdout.index(previous),
                stdout.index(current),
                f"`{previous}` should appear before `{current}`",
            )
     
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
        self.check_section_heading_order(res.stdout, sections_helping_message_target)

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
            line_description=context.HELPING_MESSAGE.ROOT.DESCRIPTION,
            messages_option=[
                context.HELPING_MESSAGE.ROOT.OPTION.HELP,
                context.HELPING_MESSAGE.ROOT.OPTION.VERSION
            ],
            messages_command=[
                context.HELPING_MESSAGE.JAVA.DESCRIPTION,
                context.HELPING_MESSAGE.INSTANCE.DESCRIPTION
            ]
        )

    def test_helping_message_command_java(self):
        self.check_helping_message_common(
            command_run=["mcl", "java", "-h"],
            line_usage="Usage: mcl java [OPTIONS] <ACTION>",
            line_description=context.HELPING_MESSAGE.JAVA.DESCRIPTION,
            messages_option=[context.HELPING_MESSAGE.ROOT.OPTION.HELP],
            messages_action=[context.HELPING_MESSAGE.JAVA.ACTION.LIST]
        )

    def test_helping_message_command_java_action_list(self):
        self.check_helping_message_common(
            command_run=["mcl", "java", "list", "-h"],
            line_usage="Usage: mcl java list [OPTIONS]",
            line_description=context.HELPING_MESSAGE.JAVA.ACTION.LIST,
            messages_option=[context.HELPING_MESSAGE.ROOT.OPTION.HELP]
        )

    def test_helping_message_command_instance(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "-h"],
            line_usage="Usage: mcl instance [OPTIONS] <ACTION>",
            line_description=context.HELPING_MESSAGE.INSTANCE.DESCRIPTION,
            messages_option=[context.HELPING_MESSAGE.ROOT.OPTION.HELP],
            messages_action=[
                context.HELPING_MESSAGE.INSTANCE.ACTION.LIST,
                context.HELPING_MESSAGE.INSTANCE.ACTION.LAUNCH,
                context.HELPING_MESSAGE.INSTANCE.ACTION.REMOVE,
                context.HELPING_MESSAGE.INSTANCE.ACTION.INSTALL,
            ]
        )

    def test_helping_message_command_instance_action_list(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "list", "-h"],
            line_usage="Usage: mcl instance list [OPTIONS]",
            line_description=context.HELPING_MESSAGE.INSTANCE.ACTION.LIST,
            messages_option=[context.HELPING_MESSAGE.ROOT.OPTION.HELP]
        )

    def test_helping_message_command_instance_action_launch(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "launch", "-h"],
            line_usage="Usage: mcl instance launch [OPTIONS] <INSTANCE_ID>",
            line_description=context.HELPING_MESSAGE.INSTANCE.ACTION.LAUNCH,
            messages_option=[context.HELPING_MESSAGE.ROOT.OPTION.HELP],
            messages_argument=[context.HELPING_MESSAGE.INSTANCE.ARGUMENT.INSTANCE_ID]
        )

    def test_helping_message_command_instance_action_remove(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "remove", "-h"],
            line_usage="Usage: mcl instance remove [OPTIONS] <INSTANCE_ID>",
            line_description=context.HELPING_MESSAGE.INSTANCE.ACTION.REMOVE,
            messages_option=[context.HELPING_MESSAGE.ROOT.OPTION.HELP],
            messages_argument=[context.HELPING_MESSAGE.INSTANCE.ARGUMENT.INSTANCE_ID]
        )

    def test_helping_message_command_instance_action_install(self):
        self.check_helping_message_common(
            command_run=["mcl", "instance", "install", "-h"],
            line_usage="Usage: mcl instance install [OPTIONS] <VERSION_ID>",
            line_description=context.HELPING_MESSAGE.INSTANCE.ACTION.INSTALL,
            messages_option=[context.HELPING_MESSAGE.ROOT.OPTION.HELP],
            messages_argument=[context.HELPING_MESSAGE.INSTANCE.ARGUMENT.VERSION_ID]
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
        self.check_section_heading_order(res.stdout, sections_target)
        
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