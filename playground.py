from agent.tests.tests import (
    test_ollama_inference, 
    test_column_standardizer, 
    test_categorize_transaction_description
)
import argparse

parser = argparse.ArgumentParser(description="Run tests for the finance advisor agent.")
parser.add_argument('--test', type=str, choices=['ollama', 'column_standardizer', 'categorize_transaction', 'all'], default='all',
                    help="Specify which test to run.")

args = parser.parse_args()


if args.test == 'ollama':
    output = test_ollama_inference()
elif args.test == 'column_standardizer':
    output = test_column_standardizer()
elif args.test == 'categorize_transaction':
    output = test_categorize_transaction_description()
elif args.test == 'all':
    output = [test_ollama_inference(),
    test_column_standardizer(),
    test_categorize_transaction_description()]


breakpoint()
