#!/usr/bin/env python3
"""
Test script for the CPT code processor.
"""
import os
import sys
import pandas as pd
from dotenv import load_dotenv
from csv_processor import CSVProcessor
from openai import OpenAI
from openai_client import OpenAIClient

def main():
    """Run the CPT code processor test."""
    # Load environment variables from .env.local
    env_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env.local")
    if os.path.exists(env_file):
        print(f"Loading environment variables from {env_file}")
        load_dotenv(env_file)
    else:
        print(f"Warning: Environment file {env_file} not found.")
    
    # Check if OpenAI API key is set
    if not os.environ.get("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable not set.")
        print("Please set the environment variable with your OpenAI API key.")
        sys.exit(1)
    
    # Check if sample file exists
    sample_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sample_cases.csv")
    if not os.path.exists(sample_file):
        print(f"Error: Sample cases file not found: {sample_file}")
        sys.exit(1)
    
    # Initialize OpenAI client
    print("Initializing OpenAI client...")
    openai_client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    
    # Initialize CPT predictor
    print("Initializing CPT code predictor...")
    cpt_predictor = OpenAIClient(use_enhanced_cpt=True)
    
    # Read raw CSV to show original format
    print(f"\nReading original CSV format from {sample_file}...")
    original_df = pd.read_csv(sample_file)
    print(f"Original columns: {original_df.columns.tolist()}")
    print(f"First row of original data: \n{original_df.iloc[0]}")
    
    # First process with basic mapping (no AI)
    print("\nProcessing CSV with basic column mapping...")
    csv_processor = CSVProcessor(openai_client=None, use_ai_mapping=False)
    df = csv_processor.read_csv(sample_file)
    print(f"Standardized columns: {df.columns.tolist()}")
    print(f"First row of standardized data: \n{df.iloc[0]}")
    
    # Process one case for CPT code prediction
    if not df.empty:
        print("\nTesting with the first case:")
        test_case = df.iloc[0]
        print(f"  Procedure: {test_case.get('procedure_type', 'N/A')}")
        print(f"  Hospital: {test_case.get('hospital', 'N/A')}")
        print(f"  Attending: {test_case.get('attending', 'N/A')}")
        
        print("\nPredicting CPT code...")
        prediction = cpt_predictor.predict_cpt_code(
            test_case.get('procedure_type', ''),
            test_case.get('hospital', None),
            test_case.get('attending', None)
        )
        
        print("\nPrediction results:")
        print(f"  CPT Code: {prediction.get('predicted_cpt_code', 'N/A')}")
        print(f"  Description: {prediction.get('cpt_description', 'N/A')}")
        print(f"  Confidence: {prediction.get('confidence', 0) * 100:.1f}%")
        print(f"  Explanation: {prediction.get('explanation', 'N/A')}")
        
        # Ask if user wants to process all cases
        process_all = input("\nWould you like to process all cases? (y/n): ").lower() == 'y'
        
        if process_all:
            print("\nProcessing all cases...")
            result_df = cpt_predictor.process_cases_dataframe(df)
            
            # Save results to a CSV file
            output_file = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sample_cases_processed.csv")
            result_df.to_csv(output_file, index=False)
            print(f"\nResults saved to {output_file}")
            
            # Print a summary of the results
            print("\nSummary of CPT code predictions:")
            for i, row in result_df.iterrows():
                print(f"{i+1}. {row.get('procedure_type', 'N/A')} -> {row.get('predicted_cpt_code', 'N/A')} ({row.get('confidence', 0) * 100:.1f}%)")
        
        # Ask if user wants to try AI-based mapping
        try_ai = input("\nWould you like to try AI-based column mapping? (y/n): ").lower() == 'y'
        
        if try_ai:
            print("\nProcessing CSV with AI-based column mapping...")
            ai_csv_processor = CSVProcessor(openai_client=openai_client, use_ai_mapping=True)
            try:
                ai_df = ai_csv_processor.read_csv(sample_file)
                print(f"AI Standardized columns: {ai_df.columns.tolist()}")
                print(f"First row of AI standardized data: \n{ai_df.iloc[0]}")
                
                # Process one case for comparison
                print("\nTesting AI-mapped first case:")
                ai_test_case = ai_df.iloc[0]
                print(f"  Procedure: {ai_test_case.get('procedure_type', 'N/A')}")
                print(f"  Hospital: {ai_test_case.get('hospital', 'N/A')}")
                print(f"  Attending: {ai_test_case.get('attending', 'N/A')}")
                
                # Compare with basic mapping
                print("\nComparing basic mapping with AI mapping:")
                for col in ['procedure_type', 'hospital', 'attending']:
                    basic_val = test_case.get(col, 'N/A')
                    ai_val = ai_test_case.get(col, 'N/A')
                    if basic_val != ai_val:
                        print(f"  {col}: Basic mapped to '{basic_val}', AI mapped to '{ai_val}'")
                    else:
                        print(f"  {col}: Both mapped to '{basic_val}'")
                
            except Exception as e:
                print(f"Error in AI-based mapping: {str(e)}")
    else:
        print("Error: No sample cases found in the file.")

if __name__ == "__main__":
    main() 