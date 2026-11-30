import subprocess
from unittest import TestCase

from mc_launcher_cli import context


helping_message_global_help = "show this help message and exit"


class TestCLI(TestCase):    
    def test_helping_message_root(self):
        res = subprocess.run(
            ["mcl", "-h"],
            capture_output=True,
            text=True,
        )

        self.assertEqual(res.returncode, 0)
        self.assertIn("usage: mcl", res.stdout)
        self.assertIn("The Minecraft launcher based on CLI", res.stdout)
        self.assertIn("Manage Java runtime", res.stdout)
        self.assertIn("Manage Minecraft instances", res.stdout)
        self.assertIn("show this help message and exit", res.stdout)
        self.assertIn("show program's version number and exit", res.stdout)

    def test_helping_message_command_java(self):
        res = subprocess.run(
            ["mcl", "java", "-h"],
            capture_output=True,
            text=True,
        )

        self.assertEqual(res.returncode, 0)
        self.assertIn("usage: mcl java", res.stdout)
        self.assertIn("List Java runtime", res.stdout)
        self.assertIn(helping_message_global_help, res.stdout)

    def test_helping_message_command_instance(self):
        res = subprocess.run(
            ["mcl", "instance", "-h"],
            capture_output=True,
            text=True,
        )

        self.assertEqual(res.returncode, 0)
        self.assertIn("usage: mcl instance", res.stdout)
        self.assertIn("List Minecraft instances", res.stdout)
        self.assertIn("Launch a Minecraft instance", res.stdout)
        self.assertIn("Remove a Minecraft instance", res.stdout)
        self.assertIn("Install a Minecraft version", res.stdout)
        self.assertIn(helping_message_global_help, res.stdout)

    def test_version_message_root(self):
        res = subprocess.run(
            ["mcl", "-v"],
            capture_output=True,
            text=True,
        )

        self.assertEqual(res.returncode, 0)
        self.assertIn(f"mcl {context.VERSION}", res.stdout)
