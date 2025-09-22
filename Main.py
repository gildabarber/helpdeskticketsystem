"""
Help Desk Ticket Analyzer
Analyzes ticket exports to identify trends and generate reports
"""

import sys
import argparse
from src.data_processor import TicketDataProcessor
from src.analyzer import TicketAnalyzer
from src.report_generator import ReportGenerator

def main():
    parser = argparse.ArgumentParser(description='Analyze help desk tickets')
    parser.add_argument('file_path', help='Path to ticket export file (CSV or Excel)')
    parser.add_argument('--output-dir', default='reports', help='Output directory for reports')
    
    args = parser.parse_args()
    
    try:
        # Step 1: Load and process data
        print("Loading ticket data...")
        processor = TicketDataProcessor(args.file_path)
        df = processor.load_data()
        df = processor.clean_data()
        df = processor.add_calculated_fields()
        
        # Step 2: Analyze data
        print("Analyzing tickets...")
        analyzer = TicketAnalyzer(df)
        
        results = {
            'basic_stats': analyzer.get_basic_stats(),
            'common_issues': analyzer.analyze_common_issues(),
            'time_patterns': analyzer.analyze_time_patterns(),
            'resolution_performance': analyzer.analyze_resolution_performance()
        }
        
        # Generate recommendations
        results['recommendations'] = analyzer.generate_recommendations(results)
        
        # Step 3: Generate reports
        print("Generating reports...")
        report_gen = ReportGenerator(results, args.output_dir)
        text_report = report_gen.generate_text_report()
        report_gen.generate_charts()
        
        print(f"\nAnalysis complete!")
        print(f"Text report: {text_report}")
        print(f"Charts saved in: {args.output_dir}/")
        
        # Quick summary to console
        basic_stats = results['basic_stats']
        print(f"\nQUICK SUMMARY:")
        print(f"Total tickets analyzed: {basic_stats['total_tickets']}")
        print(f"Average resolution time: {basic_stats.get('avg_resolution_hours', 'N/A')} hours")
        
        top_issues = results['common_issues']
        if top_issues:
            top_issue = max(top_issues.items(), key=lambda x: x[1])
            print(f"Most common issue: {top_issue[0]} ({top_issue[1]} tickets)")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
