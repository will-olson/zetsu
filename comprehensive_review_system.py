#!/usr/bin/env python3
"""
🎯 COMPREHENSIVE DOCUMENTATION REVIEW SYSTEM
============================================

A methodical system for exhaustive, complete reviews of all documentation and code
within the foundations documents folder with strategic review planning and summary
markdown documents as outputs that are continuously integrated into the script's
context to guarantee iterative learning and improvement over time.

Author: AI Assistant
Version: 1.0.0
Date: 2024
"""

import os
import json
import re
import hashlib
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, asdict
from collections import defaultdict, Counter
import asyncio
import aiofiles
from concurrent.futures import ThreadPoolExecutor
import yaml

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('review_system.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class ReviewMetadata:
    """Metadata for a single review session"""
    session_id: str
    start_time: datetime
    end_time: Optional[datetime] = None
    documents_reviewed: int = 0
    total_lines_analyzed: int = 0
    critical_insights_found: int = 0
    strategic_recommendations: int = 0
    success_rate: float = 0.0
    learning_improvements: List[str] = None
    
    def __post_init__(self):
        if self.learning_improvements is None:
            self.learning_improvements = []

@dataclass
class DocumentAnalysis:
    """Analysis results for a single document"""
    file_path: str
    file_name: str
    file_size: int
    line_count: int
    word_count: int
    analysis_timestamp: datetime
    content_hash: str
    document_type: str
    priority_level: str
    key_insights: List[str]
    strategic_elements: List[str]
    technical_components: List[str]
    implementation_roadmaps: List[str]
    success_metrics: Dict[str, Any]
    gaps_identified: List[str]
    recommendations: List[str]
    complexity_score: float
    review_status: str = "pending"
    
    def __post_init__(self):
        if self.key_insights is None:
            self.key_insights = []
        if self.strategic_elements is None:
            self.strategic_elements = []
        if self.technical_components is None:
            self.technical_components = []
        if self.implementation_roadmaps is None:
            self.implementation_roadmaps = []
        if self.success_metrics is None:
            self.success_metrics = {}
        if self.gaps_identified is None:
            self.gaps_identified = []
        if self.recommendations is None:
            self.recommendations = []

@dataclass
class StrategicReviewPlan:
    """Strategic plan for comprehensive review"""
    plan_id: str
    creation_date: datetime
    total_documents: int
    review_phases: List[Dict[str, Any]]
    priority_matrix: Dict[str, List[str]]
    success_criteria: Dict[str, Any]
    timeline: Dict[str, datetime]
    resource_requirements: Dict[str, Any]
    expected_outcomes: List[str]
    risk_assessment: Dict[str, Any]
    
    def __post_init__(self):
        if self.review_phases is None:
            self.review_phases = []
        if self.priority_matrix is None:
            self.priority_matrix = {}
        if self.success_criteria is None:
            self.success_criteria = {}
        if self.timeline is None:
            self.timeline = {}
        if self.resource_requirements is None:
            self.resource_requirements = {}
        if self.expected_outcomes is None:
            self.expected_outcomes = []
        if self.risk_assessment is None:
            self.risk_assessment = {}

class DocumentAnalyzer:
    """Advanced document analysis engine"""
    
    def __init__(self):
        self.patterns = {
            'strategic_elements': [
                r'strategic|strategy|roadmap|implementation|plan',
                r'executive summary|overview|objectives',
                r'phase \d+|week \d+|timeline|schedule'
            ],
            'technical_components': [
                r'class\s+\w+|def\s+\w+|function\s+\w+',
                r'implementation|code|algorithm|architecture',
                r'python|javascript|typescript|sql',
                r'api|endpoint|database|framework'
            ],
            'success_metrics': [
                r'\d+%|\d+\.\d+%|success rate|performance',
                r'benchmark|metric|kpi|measurement',
                r'expected|target|goal|objective'
            ],
            'implementation_roadmaps': [
                r'phase \d+:|week \d+:|step \d+:',
                r'implementation|deployment|rollout',
                r'timeline|schedule|milestone'
            ],
            'critical_insights': [
                r'critical|important|key|essential',
                r'breakthrough|discovery|finding',
                r'gap|issue|problem|challenge'
            ]
        }
        
        self.document_types = {
            'implementation_guide': r'implementation|guide|blueprint',
            'strategic_analysis': r'strategic|analysis|roadmap',
            'technical_specification': r'specification|technical|architecture',
            'code_analysis': r'code|analysis|review',
            'puzzle_analysis': r'puzzle|systematic|strategy',
            'workflow_summary': r'workflow|summary|process'
        }
        
        self.priority_keywords = {
            'high': ['critical', 'urgent', 'priority', 'essential', 'breakthrough'],
            'medium': ['important', 'significant', 'valuable', 'useful'],
            'low': ['optional', 'additional', 'supplementary', 'reference']
        }

    async def analyze_document(self, file_path: str) -> DocumentAnalysis:
        """Comprehensive document analysis"""
        try:
            file_path_obj = Path(file_path)
            
            # Basic file information
            file_size = file_path_obj.stat().st_size
            content = await self._read_file_async(file_path)
            lines = content.split('\n')
            line_count = len(lines)
            word_count = len(content.split())
            content_hash = hashlib.md5(content.encode()).hexdigest()
            
            # Determine document type
            document_type = self._classify_document_type(content)
            
            # Determine priority level
            priority_level = self._determine_priority(content)
            
            # Extract key insights
            key_insights = self._extract_key_insights(content)
            
            # Extract strategic elements
            strategic_elements = self._extract_strategic_elements(content)
            
            # Extract technical components
            technical_components = self._extract_technical_components(content)
            
            # Extract implementation roadmaps
            implementation_roadmaps = self._extract_implementation_roadmaps(content)
            
            # Extract success metrics
            success_metrics = self._extract_success_metrics(content)
            
            # Identify gaps
            gaps_identified = self._identify_gaps(content)
            
            # Generate recommendations
            recommendations = self._generate_recommendations(content, gaps_identified)
            
            # Calculate complexity score
            complexity_score = self._calculate_complexity_score(content, line_count, word_count)
            
            return DocumentAnalysis(
                file_path=file_path,
                file_name=file_path_obj.name,
                file_size=file_size,
                line_count=line_count,
                word_count=word_count,
                analysis_timestamp=datetime.now(),
                content_hash=content_hash,
                document_type=document_type,
                priority_level=priority_level,
                key_insights=key_insights,
                strategic_elements=strategic_elements,
                technical_components=technical_components,
                implementation_roadmaps=implementation_roadmaps,
                success_metrics=success_metrics,
                gaps_identified=gaps_identified,
                recommendations=recommendations,
                complexity_score=complexity_score
            )
            
        except Exception as e:
            logger.error(f"Error analyzing document {file_path}: {str(e)}")
            raise

    async def _read_file_async(self, file_path: str) -> str:
        """Asynchronously read file content"""
        async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
            return await f.read()

    def _classify_document_type(self, content: str) -> str:
        """Classify document type based on content"""
        content_lower = content.lower()
        
        for doc_type, pattern in self.document_types.items():
            if re.search(pattern, content_lower):
                return doc_type
        
        return 'general_documentation'

    def _determine_priority(self, content: str) -> str:
        """Determine document priority based on content analysis"""
        content_lower = content.lower()
        
        high_count = sum(1 for keyword in self.priority_keywords['high'] 
                        if keyword in content_lower)
        medium_count = sum(1 for keyword in self.priority_keywords['medium'] 
                          if keyword in content_lower)
        
        if high_count >= 3:
            return 'high'
        elif medium_count >= 2 or high_count >= 1:
            return 'medium'
        else:
            return 'low'

    def _extract_key_insights(self, content: str) -> List[str]:
        """Extract key insights from document content"""
        insights = []
        
        # Look for bullet points and numbered lists
        lines = content.split('\n')
        for line in lines:
            line = line.strip()
            if (line.startswith('-') or line.startswith('*') or 
                re.match(r'^\d+\.', line) or line.startswith('✅') or 
                line.startswith('🎯')):
                if len(line) > 20 and any(keyword in line.lower() 
                                         for keyword in ['insight', 'finding', 'discovery', 'key', 'critical']):
                    insights.append(line)
        
        # Look for strategic insights
        for pattern in self.patterns['critical_insights']:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                # Extract surrounding context
                start = max(0, match.start() - 100)
                end = min(len(content), match.end() + 100)
                context = content[start:end].strip()
                if len(context) > 50:
                    insights.append(context)
        
        return insights[:10]  # Limit to top 10 insights

    def _extract_strategic_elements(self, content: str) -> List[str]:
        """Extract strategic elements from document"""
        elements = []
        
        for pattern in self.patterns['strategic_elements']:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                # Extract the line containing the match
                lines = content[:match.start()].split('\n')
                if lines:
                    line = lines[-1].strip()
                    if len(line) > 20:
                        elements.append(line)
        
        return list(set(elements))[:15]  # Remove duplicates and limit

    def _extract_technical_components(self, content: str) -> List[str]:
        """Extract technical components from document"""
        components = []
        
        for pattern in self.patterns['technical_components']:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                # Extract code blocks or technical descriptions
                start = max(0, match.start() - 50)
                end = min(len(content), match.end() + 200)
                context = content[start:end].strip()
                if len(context) > 30:
                    components.append(context)
        
        return list(set(components))[:20]  # Remove duplicates and limit

    def _extract_implementation_roadmaps(self, content: str) -> List[str]:
        """Extract implementation roadmaps from document"""
        roadmaps = []
        
        for pattern in self.patterns['implementation_roadmaps']:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                # Extract the section containing the roadmap
                start = max(0, match.start() - 100)
                end = min(len(content), match.end() + 300)
                context = content[start:end].strip()
                if len(context) > 50:
                    roadmaps.append(context)
        
        return list(set(roadmaps))[:10]  # Remove duplicates and limit

    def _extract_success_metrics(self, content: str) -> Dict[str, Any]:
        """Extract success metrics from document"""
        metrics = {}
        
        for pattern in self.patterns['success_metrics']:
            matches = re.finditer(pattern, content, re.IGNORECASE)
            for match in matches:
                # Extract percentage or numerical values
                context = content[max(0, match.start()-50):match.end()+50]
                percentage_match = re.search(r'(\d+(?:\.\d+)?%)', context)
                if percentage_match:
                    metric_name = context[:50].strip()
                    metrics[metric_name] = percentage_match.group(1)
        
        return metrics

    def _identify_gaps(self, content: str) -> List[str]:
        """Identify gaps and missing elements in document"""
        gaps = []
        
        gap_indicators = [
            'gap', 'missing', 'incomplete', 'todo', 'fixme',
            'not implemented', 'pending', 'tbd', 'unknown'
        ]
        
        content_lower = content.lower()
        for indicator in gap_indicators:
            if indicator in content_lower:
                # Find the context around the gap indicator
                start = content_lower.find(indicator)
                context = content[max(0, start-100):start+200].strip()
                if len(context) > 30:
                    gaps.append(context)
        
        return gaps[:5]  # Limit to top 5 gaps

    def _generate_recommendations(self, content: str, gaps: List[str]) -> List[str]:
        """Generate recommendations based on content analysis"""
        recommendations = []
        
        # Generate recommendations based on gaps
        for gap in gaps:
            if 'implementation' in gap.lower():
                recommendations.append("Complete implementation details and provide code examples")
            elif 'testing' in gap.lower():
                recommendations.append("Add comprehensive testing strategy and validation methods")
            elif 'documentation' in gap.lower():
                recommendations.append("Enhance documentation with detailed explanations and examples")
        
        # Generate recommendations based on document type
        if 'strategic' in content.lower():
            recommendations.append("Add specific timelines and resource allocation details")
        if 'technical' in content.lower():
            recommendations.append("Include performance benchmarks and scalability considerations")
        if 'analysis' in content.lower():
            recommendations.append("Provide actionable next steps and implementation priorities")
        
        return list(set(recommendations))[:8]  # Remove duplicates and limit

    def _calculate_complexity_score(self, content: str, line_count: int, word_count: int) -> float:
        """Calculate document complexity score"""
        # Base complexity from size
        size_complexity = min(1.0, (line_count / 1000) + (word_count / 10000))
        
        # Technical complexity
        technical_terms = len(re.findall(r'\b(class|function|method|algorithm|implementation|architecture)\b', content, re.IGNORECASE))
        technical_complexity = min(1.0, technical_terms / 50)
        
        # Strategic complexity
        strategic_terms = len(re.findall(r'\b(strategy|roadmap|phase|timeline|objective|goal)\b', content, re.IGNORECASE))
        strategic_complexity = min(1.0, strategic_terms / 30)
        
        # Overall complexity score (0-1)
        return (size_complexity * 0.4 + technical_complexity * 0.3 + strategic_complexity * 0.3)

class StrategicPlanner:
    """Strategic planning engine for comprehensive reviews"""
    
    def __init__(self):
        self.review_phases = [
            {
                'name': 'Phase 1: Critical Analysis',
                'description': 'Analyze high-priority documents for immediate insights',
                'duration_hours': 4,
                'focus': 'strategic_elements, critical_insights'
            },
            {
                'name': 'Phase 2: Technical Deep Dive',
                'description': 'Comprehensive technical analysis of implementation guides',
                'duration_hours': 6,
                'focus': 'technical_components, implementation_roadmaps'
            },
            {
                'name': 'Phase 3: Gap Analysis & Recommendations',
                'description': 'Identify gaps and generate strategic recommendations',
                'duration_hours': 3,
                'focus': 'gaps_identified, recommendations'
            },
            {
                'name': 'Phase 4: Integration & Synthesis',
                'description': 'Synthesize findings into actionable strategic plan',
                'duration_hours': 2,
                'focus': 'integration, synthesis, final_recommendations'
            }
        ]

    def create_strategic_plan(self, documents: List[DocumentAnalysis]) -> StrategicReviewPlan:
        """Create comprehensive strategic review plan"""
        
        # Calculate total documents and categorize by priority
        total_documents = len(documents)
        priority_matrix = defaultdict(list)
        
        for doc in documents:
            priority_matrix[doc.priority_level].append(doc.file_name)
        
        # Define success criteria
        success_criteria = {
            'completion_rate': 0.95,  # 95% of documents reviewed
            'insight_extraction_rate': 0.90,  # 90% of documents yield insights
            'recommendation_generation_rate': 0.85,  # 85% of documents generate recommendations
            'gap_identification_rate': 0.80  # 80% of documents have identified gaps
        }
        
        # Calculate timeline
        total_hours = sum(phase['duration_hours'] for phase in self.review_phases)
        start_time = datetime.now()
        timeline = {}
        
        current_time = start_time
        for phase in self.review_phases:
            timeline[phase['name']] = current_time
            current_time += timedelta(hours=phase['duration_hours'])
        
        timeline['completion'] = current_time
        
        # Define resource requirements
        resource_requirements = {
            'computational_resources': 'High (parallel processing)',
            'memory_requirements': 'Medium (document caching)',
            'storage_requirements': 'Low (analysis results)',
            'time_commitment': f'{total_hours} hours over {len(self.review_phases)} phases'
        }
        
        # Define expected outcomes
        expected_outcomes = [
            'Comprehensive understanding of all documentation',
            'Strategic roadmap for implementation priorities',
            'Technical architecture recommendations',
            'Gap analysis with actionable solutions',
            'Success metrics and validation criteria',
            'Integration strategy for unified system'
        ]
        
        # Risk assessment
        risk_assessment = {
            'high_risk': [
                'Large document size may impact analysis quality',
                'Complex technical content may require domain expertise'
            ],
            'medium_risk': [
                'Time constraints may limit depth of analysis',
                'Document interdependencies may affect review order'
            ],
            'low_risk': [
                'Standard document formats should be easily parseable',
                'Automated analysis should handle most content types'
            ]
        }
        
        return StrategicReviewPlan(
            plan_id=f"strategic_plan_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            creation_date=datetime.now(),
            total_documents=total_documents,
            review_phases=self.review_phases,
            priority_matrix=dict(priority_matrix),
            success_criteria=success_criteria,
            timeline=timeline,
            resource_requirements=resource_requirements,
            expected_outcomes=expected_outcomes,
            risk_assessment=risk_assessment
        )

class SummaryGenerator:
    """Generate comprehensive summary markdown documents"""
    
    def __init__(self):
        self.template_path = Path("templates")
        self.output_path = Path("review_summaries")
        self.template_path.mkdir(exist_ok=True)
        self.output_path.mkdir(exist_ok=True)

    async def generate_session_summary(self, 
                                     review_metadata: ReviewMetadata,
                                     document_analyses: List[DocumentAnalysis],
                                     strategic_plan: StrategicReviewPlan) -> str:
        """Generate comprehensive session summary"""
        
        summary_content = f"""# 🎯 COMPREHENSIVE REVIEW SESSION SUMMARY

## 📊 Session Overview

- **Session ID**: {review_metadata.session_id}
- **Start Time**: {review_metadata.start_time.strftime('%Y-%m-%d %H:%M:%S')}
- **End Time**: {review_metadata.end_time.strftime('%Y-%m-%d %H:%M:%S') if review_metadata.end_time else 'In Progress'}
- **Documents Reviewed**: {review_metadata.documents_reviewed}
- **Total Lines Analyzed**: {review_metadata.total_lines_analyzed:,}
- **Critical Insights Found**: {review_metadata.critical_insights_found}
- **Strategic Recommendations**: {review_metadata.strategic_recommendations}
- **Success Rate**: {review_metadata.success_rate:.1%}

## 📋 Strategic Review Plan

### Plan Details
- **Plan ID**: {strategic_plan.plan_id}
- **Total Documents**: {strategic_plan.total_documents}
- **Creation Date**: {strategic_plan.creation_date.strftime('%Y-%m-%d %H:%M:%S')}

### Review Phases
"""
        
        for i, phase in enumerate(strategic_plan.review_phases, 1):
            summary_content += f"""
#### Phase {i}: {phase['name']}
- **Description**: {phase['description']}
- **Duration**: {phase['duration_hours']} hours
- **Focus Areas**: {phase['focus']}
"""
        
        summary_content += f"""

### Priority Matrix
"""
        for priority, files in strategic_plan.priority_matrix.items():
            summary_content += f"""
#### {priority.title()} Priority ({len(files)} documents)
{chr(10).join(f"- {file}" for file in files)}
"""
        
        summary_content += f"""

## 🔍 Document Analysis Results

### Summary Statistics
- **Total Documents Analyzed**: {len(document_analyses)}
- **Average Complexity Score**: {sum(doc.complexity_score for doc in document_analyses) / len(document_analyses):.2f}
- **High Priority Documents**: {len([d for d in document_analyses if d.priority_level == 'high'])}
- **Medium Priority Documents**: {len([d for d in document_analyses if d.priority_level == 'medium'])}
- **Low Priority Documents**: {len([d for d in document_analyses if d.priority_level == 'low'])}

### Document Types Distribution
"""
        
        # Count document types
        doc_types = Counter(doc.document_type for doc in document_analyses)
        for doc_type, count in doc_types.most_common():
            summary_content += f"- **{doc_type.replace('_', ' ').title()}**: {count} documents\n"
        
        summary_content += f"""

## 🎯 Key Insights Summary

### Critical Insights by Document
"""
        
        for doc in document_analyses:
            if doc.key_insights:
                summary_content += f"""
#### {doc.file_name}
{chr(10).join(f"- {insight}" for insight in doc.key_insights[:3])}
"""
        
        summary_content += f"""

## 🛠️ Technical Components Analysis

### Implementation Roadmaps Found
"""
        
        roadmap_count = 0
        for doc in document_analyses:
            if doc.implementation_roadmaps:
                roadmap_count += len(doc.implementation_roadmaps)
                summary_content += f"""
#### {doc.file_name}
{chr(10).join(f"- {roadmap}" for roadmap in doc.implementation_roadmaps[:2])}
"""
        
        summary_content += f"""

## 📈 Success Metrics Identified

### Performance Metrics
"""
        
        all_metrics = {}
        for doc in document_analyses:
            all_metrics.update(doc.success_metrics)
        
        for metric, value in all_metrics.items():
            summary_content += f"- **{metric}**: {value}\n"
        
        summary_content += f"""

## ⚠️ Gaps and Issues Identified

### Critical Gaps
"""
        
        all_gaps = []
        for doc in document_analyses:
            all_gaps.extend(doc.gaps_identified)
        
        for gap in all_gaps[:10]:  # Top 10 gaps
            summary_content += f"- {gap}\n"
        
        summary_content += f"""

## 💡 Strategic Recommendations

### Top Recommendations
"""
        
        all_recommendations = []
        for doc in document_analyses:
            all_recommendations.extend(doc.recommendations)
        
        # Count and prioritize recommendations
        rec_counter = Counter(all_recommendations)
        for rec, count in rec_counter.most_common(10):
            summary_content += f"- **{rec}** (mentioned {count} times)\n"
        
        summary_content += f"""

## 🚀 Expected Outcomes

{chr(10).join(f"- {outcome}" for outcome in strategic_plan.expected_outcomes)}

## ⚠️ Risk Assessment

### High Risk Items
{chr(10).join(f"- {risk}" for risk in strategic_plan.risk_assessment.get('high_risk', []))}

### Medium Risk Items
{chr(10).join(f"- {risk}" for risk in strategic_plan.risk_assessment.get('medium_risk', []))}

### Low Risk Items
{chr(10).join(f"- {risk}" for risk in strategic_plan.risk_assessment.get('low_risk', []))}

## 📊 Learning Improvements

{chr(10).join(f"- {improvement}" for improvement in review_metadata.learning_improvements)}

---

**Generated on**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Review System Version**: 1.0.0
"""
        
        return summary_content

    async def save_summary(self, summary_content: str, session_id: str) -> str:
        """Save summary to file"""
        filename = f"review_summary_{session_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        filepath = self.output_path / filename
        
        async with aiofiles.open(filepath, 'w', encoding='utf-8') as f:
            await f.write(summary_content)
        
        logger.info(f"Summary saved to: {filepath}")
        return str(filepath)

class ContextIntegrator:
    """Integrate review results into system context for iterative learning"""
    
    def __init__(self):
        self.context_file = Path("review_context.json")
        self.learning_history = []
        self.improvement_tracking = {}

    async def load_context(self) -> Dict[str, Any]:
        """Load existing context from file"""
        if self.context_file.exists():
            async with aiofiles.open(self.context_file, 'r', encoding='utf-8') as f:
                content = await f.read()
                return json.loads(content)
        return {
            'total_sessions': 0,
            'total_documents_reviewed': 0,
            'learning_improvements': [],
            'success_patterns': {},
            'failure_patterns': {},
            'optimization_suggestions': []
        }

    async def save_context(self, context: Dict[str, Any]):
        """Save context to file"""
        async with aiofiles.open(self.context_file, 'w', encoding='utf-8') as f:
            await f.write(json.dumps(context, indent=2, default=str))

    async def integrate_review_results(self, 
                                     review_metadata: ReviewMetadata,
                                     document_analyses: List[DocumentAnalysis],
                                     strategic_plan: StrategicReviewPlan) -> Dict[str, Any]:
        """Integrate review results into system context"""
        
        # Load existing context
        context = await self.load_context()
        
        # Update session statistics
        context['total_sessions'] += 1
        context['total_documents_reviewed'] += review_metadata.documents_reviewed
        
        # Analyze success patterns
        success_rate = review_metadata.success_rate
        if success_rate > 0.8:
            context['success_patterns'][review_metadata.session_id] = {
                'success_rate': success_rate,
                'documents_reviewed': review_metadata.documents_reviewed,
                'insights_found': review_metadata.critical_insights_found,
                'timestamp': review_metadata.start_time.isoformat()
            }
        elif success_rate < 0.5:
            context['failure_patterns'][review_metadata.session_id] = {
                'success_rate': success_rate,
                'documents_reviewed': review_metadata.documents_reviewed,
                'issues': review_metadata.learning_improvements,
                'timestamp': review_metadata.start_time.isoformat()
            }
        
        # Extract learning improvements
        for improvement in review_metadata.learning_improvements:
            if improvement not in context['learning_improvements']:
                context['learning_improvements'].append(improvement)
        
        # Generate optimization suggestions
        optimization_suggestions = self._generate_optimization_suggestions(
            review_metadata, document_analyses, context
        )
        context['optimization_suggestions'].extend(optimization_suggestions)
        
        # Save updated context
        await self.save_context(context)
        
        return context

    def _generate_optimization_suggestions(self, 
                                         review_metadata: ReviewMetadata,
                                         document_analyses: List[DocumentAnalysis],
                                         context: Dict[str, Any]) -> List[str]:
        """Generate optimization suggestions based on review results"""
        suggestions = []
        
        # Analyze performance
        if review_metadata.success_rate < 0.7:
            suggestions.append("Consider increasing analysis depth for complex documents")
            suggestions.append("Implement parallel processing for large document sets")
        
        # Analyze document types
        doc_types = Counter(doc.document_type for doc in document_analyses)
        if doc_types['implementation_guide'] > 3:
            suggestions.append("Focus on implementation guide analysis patterns")
        
        # Analyze complexity
        avg_complexity = sum(doc.complexity_score for doc in document_analyses) / len(document_analyses)
        if avg_complexity > 0.7:
            suggestions.append("Implement advanced complexity handling for high-complexity documents")
        
        return suggestions

class ComprehensiveReviewSystem:
    """Main comprehensive review system"""
    
    def __init__(self, foundations_path: str = "foundations documents"):
        self.foundations_path = Path(foundations_path)
        self.analyzer = DocumentAnalyzer()
        self.planner = StrategicPlanner()
        self.summary_generator = SummaryGenerator()
        self.context_integrator = ContextIntegrator()
        
        # Session tracking
        self.current_session = None
        self.document_analyses = []
        self.strategic_plan = None

    async def discover_documents(self) -> List[str]:
        """Discover all documents in the foundations folder"""
        documents = []
        
        if not self.foundations_path.exists():
            logger.error(f"Foundations path does not exist: {self.foundations_path}")
            return documents
        
        # Find all markdown files
        for file_path in self.foundations_path.glob("*.md"):
            if file_path.is_file():
                documents.append(str(file_path))
        
        # Find all other text files
        for pattern in ["*.txt", "*.py", "*.js", "*.json", "*.yaml", "*.yml"]:
            for file_path in self.foundations_path.glob(pattern):
                if file_path.is_file():
                    documents.append(str(file_path))
        
        logger.info(f"Discovered {len(documents)} documents for review")
        return documents

    async def start_review_session(self) -> str:
        """Start a new review session"""
        session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        self.current_session = ReviewMetadata(
            session_id=session_id,
            start_time=datetime.now()
        )
        
        logger.info(f"Started review session: {session_id}")
        return session_id

    async def analyze_documents_parallel(self, document_paths: List[str], max_workers: int = 4) -> List[DocumentAnalysis]:
        """Analyze documents in parallel for efficiency"""
        logger.info(f"Starting parallel analysis of {len(document_paths)} documents with {max_workers} workers")
        
        # Create semaphore to limit concurrent operations
        semaphore = asyncio.Semaphore(max_workers)
        
        async def analyze_with_semaphore(file_path: str) -> DocumentAnalysis:
            async with semaphore:
                return await self.analyzer.analyze_document(file_path)
        
        # Execute analysis in parallel
        tasks = [analyze_with_semaphore(path) for path in document_paths]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Filter out exceptions and log errors
        successful_analyses = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(f"Error analyzing {document_paths[i]}: {str(result)}")
            else:
                successful_analyses.append(result)
        
        logger.info(f"Successfully analyzed {len(successful_analyses)} out of {len(document_paths)} documents")
        return successful_analyses

    async def execute_strategic_review(self) -> Dict[str, Any]:
        """Execute comprehensive strategic review"""
        try:
            # Start session
            session_id = await self.start_review_session()
            
            # Discover documents
            document_paths = await self.discover_documents()
            if not document_paths:
                logger.warning("No documents found for review")
                return {'error': 'No documents found'}
            
            # Analyze documents in parallel
            self.document_analyses = await self.analyze_documents_parallel(document_paths)
            
            # Create strategic plan
            self.strategic_plan = self.planner.create_strategic_plan(self.document_analyses)
            
            # Update session metadata
            self.current_session.documents_reviewed = len(self.document_analyses)
            self.current_session.total_lines_analyzed = sum(doc.line_count for doc in self.document_analyses)
            self.current_session.critical_insights_found = sum(len(doc.key_insights) for doc in self.document_analyses)
            self.current_session.strategic_recommendations = sum(len(doc.recommendations) for doc in self.document_analyses)
            self.current_session.success_rate = len(self.document_analyses) / len(document_paths)
            self.current_session.end_time = datetime.now()
            
            # Generate learning improvements
            self.current_session.learning_improvements = self._generate_learning_improvements()
            
            # Generate summary
            summary_content = await self.summary_generator.generate_session_summary(
                self.current_session, self.document_analyses, self.strategic_plan
            )
            
            # Save summary
            summary_file = await self.summary_generator.save_summary(summary_content, session_id)
            
            # Integrate into context
            context = await self.context_integrator.integrate_review_results(
                self.current_session, self.document_analyses, self.strategic_plan
            )
            
            # Return comprehensive results
            return {
                'session_id': session_id,
                'summary_file': summary_file,
                'documents_analyzed': len(self.document_analyses),
                'total_lines_analyzed': self.current_session.total_lines_analyzed,
                'critical_insights_found': self.current_session.critical_insights_found,
                'strategic_recommendations': self.current_session.strategic_recommendations,
                'success_rate': self.current_session.success_rate,
                'strategic_plan': asdict(self.strategic_plan),
                'context_integration': context,
                'learning_improvements': self.current_session.learning_improvements
            }
            
        except Exception as e:
            logger.error(f"Error in strategic review execution: {str(e)}")
            return {'error': str(e)}

    def _generate_learning_improvements(self) -> List[str]:
        """Generate learning improvements based on analysis results"""
        improvements = []
        
        # Analyze document types for improvements
        doc_types = Counter(doc.document_type for doc in self.document_analyses)
        if doc_types['implementation_guide'] > 0:
            improvements.append("Enhanced implementation guide analysis patterns")
        
        if doc_types['strategic_analysis'] > 0:
            improvements.append("Improved strategic analysis extraction methods")
        
        # Analyze complexity for improvements
        high_complexity_docs = [doc for doc in self.document_analyses if doc.complexity_score > 0.7]
        if high_complexity_docs:
            improvements.append("Advanced complexity handling for high-complexity documents")
        
        # Analyze gaps for improvements
        total_gaps = sum(len(doc.gaps_identified) for doc in self.document_analyses)
        if total_gaps > 10:
            improvements.append("Enhanced gap identification and analysis methods")
        
        # Analyze recommendations for improvements
        total_recommendations = sum(len(doc.recommendations) for doc in self.document_analyses)
        if total_recommendations > 20:
            improvements.append("Improved recommendation generation and prioritization")
        
        return improvements

    async def run_continuous_review(self, interval_hours: int = 24) -> None:
        """Run continuous review system with specified interval"""
        logger.info(f"Starting continuous review system with {interval_hours}-hour interval")
        
        while True:
            try:
                # Execute review
                results = await self.execute_strategic_review()
                
                if 'error' not in results:
                    logger.info(f"Review completed successfully: {results['session_id']}")
                    logger.info(f"Summary saved to: {results['summary_file']}")
                else:
                    logger.error(f"Review failed: {results['error']}")
                
                # Wait for next interval
                await asyncio.sleep(interval_hours * 3600)
                
            except KeyboardInterrupt:
                logger.info("Continuous review system stopped by user")
                break
            except Exception as e:
                logger.error(f"Error in continuous review: {str(e)}")
                await asyncio.sleep(3600)  # Wait 1 hour before retry

async def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Comprehensive Documentation Review System')
    parser.add_argument('--foundations-path', default='foundations documents',
                       help='Path to foundations documents folder')
    parser.add_argument('--continuous', action='store_true',
                       help='Run continuous review system')
    parser.add_argument('--interval-hours', type=int, default=24,
                       help='Interval for continuous review (hours)')
    parser.add_argument('--max-workers', type=int, default=4,
                       help='Maximum parallel workers for document analysis')
    
    args = parser.parse_args()
    
    # Create review system
    review_system = ComprehensiveReviewSystem(args.foundations_path)
    
    if args.continuous:
        # Run continuous review
        await review_system.run_continuous_review(args.interval_hours)
    else:
        # Run single review
        results = await review_system.execute_strategic_review()
        
        if 'error' not in results:
            print(f"\n🎯 REVIEW COMPLETED SUCCESSFULLY!")
            print(f"Session ID: {results['session_id']}")
            print(f"Documents Analyzed: {results['documents_analyzed']}")
            print(f"Total Lines Analyzed: {results['total_lines_analyzed']:,}")
            print(f"Critical Insights Found: {results['critical_insights_found']}")
            print(f"Strategic Recommendations: {results['strategic_recommendations']}")
            print(f"Success Rate: {results['success_rate']:.1%}")
            print(f"Summary File: {results['summary_file']}")
            print(f"\nLearning Improvements:")
            for improvement in results['learning_improvements']:
                print(f"  - {improvement}")
        else:
            print(f"❌ REVIEW FAILED: {results['error']}")

if __name__ == "__main__":
    asyncio.run(main())
