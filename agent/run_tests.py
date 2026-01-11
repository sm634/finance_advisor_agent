#!/usr/bin/env python3
"""
Comprehensive Test Runner for Finance Advisor Agent

This script provides a flexible interface to run pytest tests across the project.
It supports running individual test files, test categories, or all tests at once.

Usage:
    python agent/run_tests.py --all                    # Run all tests
    python agent/run_tests.py --agents                 # Run agent tests only
    python agent/run_tests.py --services               # Run service tests only
    python agent/run_tests.py --tools                  # Run tool tests only
    python agent/run_tests.py --integration            # Run integration tests only
    python agent/run_tests.py --file tests.py          # Run specific file
    python agent/run_tests.py --verbose                # Verbose output
    python agent/run_tests.py --coverage               # Run with coverage
    python agent/run_tests.py --markers smoke          # Run tests with specific marker
"""

import argparse
import sys
import os
from pathlib import Path
from typing import List, Optional
import subprocess


class TestRunner:
    """Test runner for managing and executing pytest tests."""

    def __init__(self, project_root: Path):
        """
        Initialize test runner.

        Args:
            project_root: Root directory of the project
        """
        self.project_root = project_root
        self.tests_dir = project_root / "agent" / "tests"

        # Test categories based on directory structure
        self.test_categories = {
            "agents": self.tests_dir / "test_agents",
            "services": self.tests_dir / "test_services",
            "tools": self.tests_dir / "test_tools",
            "integration": self.tests_dir / "test_integration",
        }

    def build_pytest_command(
        self,
        test_paths: List[Path],
        verbose: bool = False,
        coverage: bool = False,
        markers: Optional[str] = None,
        keyword: Optional[str] = None,
        failfast: bool = False,
        capture: str = "auto",
        extra_args: List[str] = None
    ) -> List[str]:
        """
        Build pytest command with specified options.

        Args:
            test_paths: List of test file/directory paths
            verbose: Enable verbose output
            coverage: Enable coverage reporting
            markers: Test markers to filter by
            keyword: Keyword expression to filter tests
            failfast: Stop on first failure
            capture: Output capture mode (auto, no, sys, fd)
            extra_args: Additional pytest arguments

        Returns:
            Command as list of strings
        """
        cmd = ["pytest"]

        # Add test paths
        for path in test_paths:
            cmd.append(str(path))

        # Verbosity
        if verbose:
            cmd.append("-v")
        else:
            cmd.append("-q")

        # Coverage
        if coverage:
            cmd.extend([
                "--cov=agent",
                "--cov-report=html",
                "--cov-report=term-missing"
            ])

        # Markers
        if markers:
            cmd.extend(["-m", markers])

        # Keyword filtering
        if keyword:
            cmd.extend(["-k", keyword])

        # Fail fast
        if failfast:
            cmd.append("-x")

        # Output capture
        if capture != "auto":
            cmd.append(f"--capture={capture}")

        # Show local variables on failure
        cmd.append("-l")

        # Show summary of all test outcomes
        cmd.append("-ra")

        # Add extra arguments
        if extra_args:
            cmd.extend(extra_args)

        return cmd

    def run_tests(
        self,
        categories: List[str] = None,
        test_file: Optional[str] = None,
        **kwargs
    ) -> int:
        """
        Run tests based on specified criteria.

        Args:
            categories: List of test categories to run
            test_file: Specific test file to run
            **kwargs: Additional pytest options

        Returns:
            Exit code from pytest
        """
        test_paths = []

        if test_file:
            # Run specific file
            file_path = self.tests_dir / test_file
            if not file_path.exists():
                # Try finding it in subdirectories
                found = False
                for category_path in self.test_categories.values():
                    potential_path = category_path / test_file
                    if potential_path.exists():
                        file_path = potential_path
                        found = True
                        break

                if not found:
                    print(f"❌ Error: Test file not found: {test_file}")
                    print(f"   Searched in: {self.tests_dir}")
                    return 1

            test_paths.append(file_path)
            print(f"🧪 Running test file: {file_path.relative_to(self.project_root)}")

        elif categories:
            # Run specified categories
            for category in categories:
                if category not in self.test_categories:
                    print(f"❌ Error: Unknown test category: {category}")
                    print(f"   Available categories: {', '.join(self.test_categories.keys())}")
                    return 1

                category_path = self.test_categories[category]
                if category_path.exists():
                    test_paths.append(category_path)
                    print(f"🧪 Including {category} tests: {category_path.relative_to(self.project_root)}")
                else:
                    print(f"⚠️  Warning: {category} test directory not found: {category_path}")
        else:
            # Run all tests
            test_paths.append(self.tests_dir)
            print(f"🧪 Running all tests in: {self.tests_dir.relative_to(self.project_root)}")

        if not test_paths:
            print("❌ Error: No test paths specified")
            return 1

        # Build and run pytest command
        cmd = self.build_pytest_command(test_paths, **kwargs)

        print("\n" + "=" * 70)
        print(f"📋 Command: {' '.join(cmd)}")
        print("=" * 70 + "\n")

        try:
            result = subprocess.run(cmd, cwd=str(self.project_root))
            return result.returncode
        except FileNotFoundError:
            print("❌ Error: pytest not found. Install it with: pip install pytest")
            return 1
        except KeyboardInterrupt:
            print("\n\n⚠️  Tests interrupted by user")
            return 130

    def list_tests(self) -> None:
        """List all available tests."""
        print("\n" + "=" * 70)
        print("📋 Available Tests")
        print("=" * 70 + "\n")

        for category, path in self.test_categories.items():
            print(f"📁 {category.upper()}")
            if path.exists():
                test_files = sorted(path.glob("test_*.py"))
                if test_files:
                    for test_file in test_files:
                        print(f"   ├─ {test_file.name}")
                else:
                    print(f"   └─ (no test files found)")
            else:
                print(f"   └─ (directory not found)")
            print()

        # Check for tests in root tests directory
        root_tests = sorted(self.tests_dir.glob("test_*.py"))
        if root_tests:
            print("📁 ROOT TESTS")
            for test_file in root_tests:
                print(f"   ├─ {test_file.name}")
            print()


def main():
    """Main entry point for test runner."""
    parser = argparse.ArgumentParser(
        description="Finance Advisor Agent Test Runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --all                      Run all tests
  %(prog)s --agents --verbose         Run agent tests with verbose output
  %(prog)s --services --coverage      Run service tests with coverage
  %(prog)s --file test_llm_manager.py Run specific test file
  %(prog)s --markers smoke            Run tests marked as 'smoke'
  %(prog)s --keyword "llm"            Run tests matching keyword 'llm'
  %(prog)s --list                     List all available tests
        """
    )

    # Test selection options
    test_group = parser.add_argument_group("Test Selection")
    test_group.add_argument(
        "--all",
        action="store_true",
        help="Run all tests"
    )
    test_group.add_argument(
        "--agents",
        action="store_true",
        help="Run agent tests (test_agents/)"
    )
    test_group.add_argument(
        "--services",
        action="store_true",
        help="Run service tests (test_services/)"
    )
    test_group.add_argument(
        "--tools",
        action="store_true",
        help="Run tool tests (test_tools/)"
    )
    test_group.add_argument(
        "--integration",
        action="store_true",
        help="Run integration tests (test_integration/)"
    )
    test_group.add_argument(
        "--file",
        type=str,
        metavar="FILENAME",
        help="Run specific test file (e.g., test_llm_manager.py)"
    )

    # Output and reporting options
    output_group = parser.add_argument_group("Output Options")
    output_group.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Verbose output"
    )
    output_group.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Minimal output"
    )
    output_group.add_argument(
        "--capture",
        choices=["auto", "no", "sys", "fd"],
        default="auto",
        help="Output capture mode (default: auto)"
    )

    # Coverage options
    coverage_group = parser.add_argument_group("Coverage Options")
    coverage_group.add_argument(
        "--coverage",
        action="store_true",
        help="Run tests with coverage reporting"
    )

    # Test filtering options
    filter_group = parser.add_argument_group("Test Filtering")
    filter_group.add_argument(
        "-m", "--markers",
        type=str,
        metavar="MARKER",
        help="Run tests matching marker expression (e.g., 'smoke', 'not slow')"
    )
    filter_group.add_argument(
        "-k", "--keyword",
        type=str,
        metavar="EXPRESSION",
        help="Run tests matching keyword expression"
    )

    # Execution options
    exec_group = parser.add_argument_group("Execution Options")
    exec_group.add_argument(
        "-x", "--failfast",
        action="store_true",
        help="Stop on first failure"
    )
    exec_group.add_argument(
        "--pdb",
        action="store_true",
        help="Start debugger on failures"
    )

    # Information options
    info_group = parser.add_argument_group("Information")
    info_group.add_argument(
        "--list",
        action="store_true",
        help="List all available tests"
    )
    info_group.add_argument(
        "--collect-only",
        action="store_true",
        help="Show which tests would be run without executing them"
    )

    # Parse arguments
    args = parser.parse_args()

    # Get project root (assuming script is in agent/ directory)
    script_path = Path(__file__).resolve()
    project_root = script_path.parent.parent

    # Initialize test runner
    runner = TestRunner(project_root)

    # Handle list command
    if args.list:
        runner.list_tests()
        return 0

    # Determine which categories to run
    categories = []
    if args.agents:
        categories.append("agents")
    if args.services:
        categories.append("services")
    if args.tools:
        categories.append("tools")
    if args.integration:
        categories.append("integration")

    # If --all or no specific category selected, run all
    if args.all or (not categories and not args.file):
        categories = None  # Will run all tests

    # Build extra pytest arguments
    extra_args = []
    if args.pdb:
        extra_args.append("--pdb")
    if args.collect_only:
        extra_args.append("--collect-only")
    if args.quiet:
        args.verbose = False

    # Run tests
    exit_code = runner.run_tests(
        categories=categories,
        test_file=args.file,
        verbose=args.verbose,
        coverage=args.coverage,
        markers=args.markers,
        keyword=args.keyword,
        failfast=args.failfast,
        capture=args.capture,
        extra_args=extra_args
    )

    # Print summary
    print("\n" + "=" * 70)
    if exit_code == 0:
        print("✅ ALL TESTS PASSED")
    else:
        print(f"❌ TESTS FAILED (exit code: {exit_code})")
    print("=" * 70 + "\n")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
