"""The Minecraft launcher based on CLI"""

import argparse

from mc_launcher_cli import context
from mc_launcher_cli.cli_help import CLIArgumentParser
from mc_launcher_cli.env import init_project_data
from mc_launcher_cli.env import get_javas
from mc_launcher_cli.env import get_minecrafts
from mc_launcher_cli.log import get_logger
from mc_launcher_cli.service import print_table


def list_java(args: argparse.Namespace):
    if not (javas := get_javas()):
        print("No Java runtimes found.")
        return

    print_table(javas, ("VERSION", "IMPLEMENTOR", "OS_ARCH", "HOME"))
    ...


def list_instance(args: argparse.Namespace):
    if not (minecrafts := get_minecrafts()):
        print("No Minecraft instances found.")
        return

    print_table(minecrafts, ("ID", "VERSION", "HOME"))


def launch_instance(args: argparse.Namespace):
    print(f"Launch is not implemented: {args.instance_id}")


def remove_instance(args: argparse.Namespace):
    print(f"Remove is not implemented: {args.instance_id}")


def install_instance(args: argparse.Namespace):
    print(f"Install is not implemented: {args.version}")


def create_parser():
    # Root
    parser = CLIArgumentParser(
        prog="mcl",
        description=__doc__,
        usage="%(prog)s [OPTIONS] <COMMAND>",
    )
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"%(prog)s {context.VERSION}",
    )
    parser.set_defaults(parser_help=parser)
    parser_commands = parser.add_subparsers(
        dest="command",
        title="Commands",
        parser_class=CLIArgumentParser,
    )

    # Java
    parser_java = parser_commands.add_parser(
        "java",
        help="Manage Java runtime",
        description="Manage Java runtime",
        usage="%(prog)s [OPTIONS] <ACTION>",
    )
    parser_java.set_defaults(parser_help=parser_java)
    parser_java_actions = parser_java.add_subparsers(
        dest="action",
        title="Actions",
        parser_class=CLIArgumentParser,
    )

    parser_java_list = parser_java_actions.add_parser(
        "list",
        help="List Java runtime",
        description="List Java runtime",
        usage="%(prog)s [OPTIONS]",
    )
    parser_java_list.set_defaults(handler=list_java)

    # Instance
    parser_instance = parser_commands.add_parser(
        "instance",
        help="Manage Minecraft instances",
        description="Manage Minecraft instances",
        usage="%(prog)s [OPTIONS] <ACTION>",
    )
    parser_instance.set_defaults(parser_help=parser_instance)
    parser_instance_actions = parser_instance.add_subparsers(
        dest="action",
        title="Actions",
        parser_class=CLIArgumentParser,
    )

    parser_instance_list = parser_instance_actions.add_parser(
        "list",
        help="List Minecraft instances",
        description="List Minecraft instances",
        usage="%(prog)s [OPTIONS]",
    )
    parser_instance_list.set_defaults(handler=list_instance)

    parser_instance_launch = parser_instance_actions.add_parser(
        "launch",
        help="Launch a Minecraft instance",
        description="Launch a Minecraft instance",
        usage="%(prog)s [OPTIONS] <INSTANCE_ID>",
    )
    parser_instance_launch_arguments = parser_instance_launch.add_argument_group("Arguments")
    parser_instance_launch_arguments.add_argument(
        "instance_id",
        metavar="<INSTANCE_ID>",
        help="Minecraft instance ID",
    )
    parser_instance_launch.set_defaults(handler=launch_instance)

    parser_instance_remove = parser_instance_actions.add_parser(
        "remove",
        help="Remove a Minecraft instance",
        description="Remove a Minecraft instance",
        usage="%(prog)s [OPTIONS] <INSTANCE_ID>",
    )
    parser_instance_remove_arguments = parser_instance_remove.add_argument_group("Arguments")
    parser_instance_remove_arguments.add_argument(
        "instance_id",
        metavar="<INSTANCE_ID>",
        help="Minecraft instance ID",
    )
    parser_instance_remove.set_defaults(handler=remove_instance)

    parser_instance_install = parser_instance_actions.add_parser(
        "install",
        help="Install a Minecraft version",
        description="Install a Minecraft version",
        usage="%(prog)s [OPTIONS] <VERSION_ID>",
    )
    parser_instance_install_arguments = parser_instance_install.add_argument_group("Arguments")
    parser_instance_install_arguments.add_argument(
        "version",
        metavar="<VERSION_ID>",
        help="Minecraft version ID",
    )
    parser_instance_install.set_defaults(handler=install_instance)

    return parser


def main():
    init_project_data()
    logger = get_logger("mc_launcher_cli")
    parser = create_parser()
    args = parser.parse_args()

    if not hasattr(args, "handler"):
        args.parser_help.print_help()
        return

    args.handler(args)
    

if __name__ == "__main__":
    main()