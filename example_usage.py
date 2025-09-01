#!/usr/bin/env python3
"""
🎯 COMPREHENSIVE REVIEW SYSTEM - USAGE EXAMPLES
===============================================

This file demonstrates how to use the Comprehensive Review System
for methodical documentation and code analysis.

Author: AI Assistant
Version: 1.0.0
"""

import asyncio
import sys
from pathlib import Path

# Add the current directory to Python path to import our module
sys.path.append(str(Path(__file__).parent))

from comprehensive_review_system import ComprehensiveReviewSystem

async def example_single_review():
    """Example: Run a single comprehensive review session"""
    print("🎯 Running Single Review Session Example")
    print("=" * 50)
    
    # Create review system instance
    review_system = ComprehensiveReviewSystem("foundations documents")
    
    # Execute comprehensive review
    results = await review_system.execute_strategic_review()
    
    if 'error' not in results:
        print(f"\n✅ REVIEW COMPLETED SUCCESSFULLY!")
        print(f"Session ID: {results['session_id']}")
        print(f"Documents Analyzed: {results['documents_analyzed']}")
        print(f"Total Lines Analyzed: {results['total_lines_analyzed']:,}")
        print(f"Critical Insights Found: {results['critical_insights_found']}")
        print(f"Strategic Recommendations: {results['strategic_recommendations']}")
        print(f"Success Rate: {results['success_rate']:.1%}")
        print(f"Summary File: {results['summary_file']}")
        
        print(f"\n📚 Learning Improvements:")
        for improvement in results['learning_improvements']:
            print(f"  • {improvement}")
        
        print(f"\n📊 Strategic Plan Overview:")
        plan = results['strategic_plan']
        print(f"  • Total Documents: {plan['total_documents']}")
        print(f"  • Review Phases: {len(plan['review_phases'])}")
        print(f"  • High Priority: {len(plan['priority_matrix'].get('high', []))}")
        print(f"  • Medium Priority: {len(plan['priority_matrix'].get('medium', []))}")
        print(f"  • Low Priority: {len(plan['priority_matrix'].get('low', []))}")
        
    else:
        print(f"❌ REVIEW FAILED: {results['error']}")

async def example_continuous_review():
    """Example: Run continuous review system (demo with short interval)"""
    print("\n🔄 Running Continuous Review Example (Demo Mode)")
    print("=" * 50)
    print("Note: This will run for 2 iterations with 30-second intervals")
    print("Press Ctrl+C to stop early")
    
    # Create review system instance
    review_system = ComprehensiveReviewSystem("foundations documents")
    
    try:
        # Run continuous review with short interval for demo
        await run_continuous_demo(review_system, iterations=2, interval_seconds=30)
    except KeyboardInterrupt:
        print("\n⏹️ Continuous review stopped by user")

async def run_continuous_demo(review_system, iterations=2, interval_seconds=30):
    """Demo version of continuous review with limited iterations"""
    for i in range(iterations):
        print(f"\n🔄 Running iteration {i+1}/{iterations}")
        
        # Execute review
        results = await review_system.execute_strategic_review()
        
        if 'error' not in results:
            print(f"✅ Iteration {i+1} completed successfully")
            print(f"   Session: {results['session_id']}")
            print(f"   Documents: {results['documents_analyzed']}")
            print(f"   Success Rate: {results['success_rate']:.1%}")
        else:
            print(f"❌ Iteration {i+1} failed: {results['error']}")
        
        # Wait for next iteration (except for last one)
        if i < iterations - 1:
            print(f"⏳ Waiting {interval_seconds} seconds for next iteration...")
            await asyncio.sleep(interval_seconds)
    
    print(f"\n🎉 Demo completed! Ran {iterations} iterations successfully.")

async def example_custom_analysis():
    """Example: Custom analysis with specific configuration"""
    print("\n⚙️ Running Custom Analysis Example")
    print("=" * 50)
    
    # Create review system with custom path
    review_system = ComprehensiveReviewSystem("foundations documents")
    
    # Discover documents first
    documents = await review_system.discover_documents()
    print(f"📁 Discovered {len(documents)} documents:")
    for doc in documents[:5]:  # Show first 5
        print(f"  • {Path(doc).name}")
    if len(documents) > 5:
        print(f"  ... and {len(documents) - 5} more")
    
    # Analyze documents with custom worker count
    print(f"\n🔍 Analyzing documents with 2 workers...")
    analyses = await review_system.analyze_documents_parallel(documents, max_workers=2)
    
    print(f"✅ Analysis completed:")
    print(f"  • Successfully analyzed: {len(analyses)} documents")
    print(f"  • Total lines analyzed: {sum(doc.line_count for doc in analyses):,}")
    print(f"  • Average complexity: {sum(doc.complexity_score for doc in analyses) / len(analyses):.2f}")
    
    # Show document type distribution
    from collections import Counter
    doc_types = Counter(doc.document_type for doc in analyses)
    print(f"\n📊 Document Types:")
    for doc_type, count in doc_types.most_common():
        print(f"  • {doc_type.replace('_', ' ').title()}: {count}")
    
    # Show priority distribution
    priorities = Counter(doc.priority_level for doc in analyses)
    print(f"\n🎯 Priority Levels:")
    for priority, count in priorities.most_common():
        print(f"  • {priority.title()}: {count}")

async def example_context_integration():
    """Example: Demonstrate context integration and learning"""
    print("\n🧠 Running Context Integration Example")
    print("=" * 50)
    
    # Create review system
    review_system = ComprehensiveReviewSystem("foundations documents")
    
    # Run a review session
    results = await review_system.execute_strategic_review()
    
    if 'error' not in results:
        print("✅ Review completed, integrating into context...")
        
        # Show context integration results
        context = results.get('context_integration', {})
        print(f"\n📈 Context Integration Results:")
        print(f"  • Total sessions: {context.get('total_sessions', 0)}")
        print(f"  • Total documents reviewed: {context.get('total_documents_reviewed', 0)}")
        print(f"  • Learning improvements: {len(context.get('learning_improvements', []))}")
        print(f"  • Success patterns: {len(context.get('success_patterns', {}))}")
        print(f"  • Optimization suggestions: {len(context.get('optimization_suggestions', []))}")
        
        # Show learning improvements
        if context.get('learning_improvements'):
            print(f"\n🎓 Learning Improvements:")
            for improvement in context['learning_improvements'][:5]:
                print(f"  • {improvement}")
        
        # Show optimization suggestions
        if context.get('optimization_suggestions'):
            print(f"\n⚡ Optimization Suggestions:")
            for suggestion in context['optimization_suggestions'][:3]:
                print(f"  • {suggestion}")
    else:
        print(f"❌ Review failed: {results['error']}")

async def main():
    """Main function to run all examples"""
    print("🎯 COMPREHENSIVE REVIEW SYSTEM - USAGE EXAMPLES")
    print("=" * 60)
    print("This script demonstrates various ways to use the review system.")
    print("Choose an example to run:\n")
    
    examples = [
        ("Single Review Session", example_single_review),
        ("Custom Analysis", example_custom_analysis),
        ("Context Integration", example_context_integration),
        ("Continuous Review (Demo)", example_continuous_review),
    ]
    
    for i, (name, func) in enumerate(examples, 1):
        print(f"{i}. {name}")
    
    print(f"{len(examples) + 1}. Run all examples")
    print("0. Exit")
    
    try:
        choice = input(f"\nEnter your choice (0-{len(examples) + 1}): ").strip()
        
        if choice == "0":
            print("👋 Goodbye!")
            return
        elif choice == str(len(examples) + 1):
            # Run all examples
            for name, func in examples:
                print(f"\n{'='*60}")
                print(f"Running: {name}")
                print('='*60)
                await func()
                print(f"\n✅ {name} completed!")
        else:
            # Run specific example
            try:
                choice_idx = int(choice) - 1
                if 0 <= choice_idx < len(examples):
                    name, func = examples[choice_idx]
                    print(f"\n{'='*60}")
                    print(f"Running: {name}")
                    print('='*60)
                    await func()
                    print(f"\n✅ {name} completed!")
                else:
                    print("❌ Invalid choice!")
            except ValueError:
                print("❌ Invalid input!")
    
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    asyncio.run(main())
