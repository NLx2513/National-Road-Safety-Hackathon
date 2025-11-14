"""
Road Safety Infrastructure Comparative Analysis Tool
Hackathon Project: National Road Safety Hackathon 2025

This tool performs a comparative analysis of road infrastructure elements
using Crash Modification Factors (CMF) to estimate safety impacts.
"""

import json
import statistics
from dataclasses import dataclass, asdict
from typing import List, Dict, Tuple
from enum import Enum


class InfrastructureElement(Enum):
    """Enumeration of road infrastructure elements for analysis."""
    PAVEMENT_QUALITY = "Pavement Quality"
    LANE_MARKINGS = "Lane Markings"
    GUARDRAILS = "Guardrails"
    LIGHTING = "Street Lighting"
    SIGNAGE = "Signage"
    INTERSECTION_DESIGN = "Intersection Design"


@dataclass
class InfrastructureMetric:
    """Represents a single infrastructure metric with CMF data."""
    element: str
    condition: str  # Good, Fair, Poor
    cmf: float  # Crash Modification Factor (0.0-2.0, where <1.0 = reduction)
    confidence_interval: Tuple[float, float]  # 95% CI for the CMF
    description: str
    typical_cost_per_km: float  # USD
    implementation_time_months: int


class RoadSafetyAnalyzer:
    """
    Analyzes and compares road infrastructure elements for safety impact.
    Uses Crash Modification Factors based on FHWA and iRAP methodologies.
    """

    def __init__(self):
        """Initialize the analyzer with baseline infrastructure metrics."""
        self.metrics: List[InfrastructureMetric] = self._load_baseline_metrics()
        self.baseline_crashes_per_year = 100  # Per 100 km of road

    def _load_baseline_metrics(self) -> List[InfrastructureMetric]:
        """
        Load baseline infrastructure metrics with CMF values.
        CMF values are based on FHWA CMF Clearinghouse data.
        """
        return [
            # Pavement Quality
            InfrastructureMetric(
                element=InfrastructureElement.PAVEMENT_QUALITY.value,
                condition="Good",
                cmf=0.85,
                confidence_interval=(0.78, 0.92),
                description="Well-maintained asphalt with good friction",
                typical_cost_per_km=150000,
                implementation_time_months=3
            ),
            InfrastructureMetric(
                element=InfrastructureElement.PAVEMENT_QUALITY.value,
                condition="Fair",
                cmf=1.0,
                confidence_interval=(0.95, 1.05),
                description="Moderate wear with acceptable friction",
                typical_cost_per_km=75000,
                implementation_time_months=2
            ),
            InfrastructureMetric(
                element=InfrastructureElement.PAVEMENT_QUALITY.value,
                condition="Poor",
                cmf=1.35,
                confidence_interval=(1.22, 1.48),
                description="Significant wear, potholes, reduced friction",
                typical_cost_per_km=0,
                implementation_time_months=0
            ),
            # Lane Markings
            InfrastructureMetric(
                element=InfrastructureElement.LANE_MARKINGS.value,
                condition="Good",
                cmf=0.88,
                confidence_interval=(0.81, 0.95),
                description="Clear, reflective markings with high visibility",
                typical_cost_per_km=8000,
                implementation_time_months=1
            ),
            InfrastructureMetric(
                element=InfrastructureElement.LANE_MARKINGS.value,
                condition="Fair",
                cmf=1.0,
                confidence_interval=(0.95, 1.05),
                description="Visible but fading markings",
                typical_cost_per_km=4000,
                implementation_time_months=1
            ),
            InfrastructureMetric(
                element=InfrastructureElement.LANE_MARKINGS.value,
                condition="Poor",
                cmf=1.28,
                confidence_interval=(1.15, 1.41),
                description="Barely visible or missing markings",
                typical_cost_per_km=0,
                implementation_time_months=0
            ),
            # Guardrails
            InfrastructureMetric(
                element=InfrastructureElement.GUARDRAILS.value,
                condition="Good",
                cmf=0.92,
                confidence_interval=(0.85, 0.99),
                description="Modern guardrails with proper installation",
                typical_cost_per_km=120000,
                implementation_time_months=4
            ),
            InfrastructureMetric(
                element=InfrastructureElement.GUARDRAILS.value,
                condition="Fair",
                cmf=1.0,
                confidence_interval=(0.95, 1.05),
                description="Older guardrails in acceptable condition",
                typical_cost_per_km=60000,
                implementation_time_months=2
            ),
            InfrastructureMetric(
                element=InfrastructureElement.GUARDRAILS.value,
                condition="Poor",
                cmf=1.22,
                confidence_interval=(1.10, 1.34),
                description="Damaged or missing guardrails",
                typical_cost_per_km=0,
                implementation_time_months=0
            ),
            # Street Lighting
            InfrastructureMetric(
                element=InfrastructureElement.LIGHTING.value,
                condition="Good",
                cmf=0.80,
                confidence_interval=(0.72, 0.88),
                description="LED lighting with high illumination (>20 lux)",
                typical_cost_per_km=95000,
                implementation_time_months=3
            ),
            InfrastructureMetric(
                element=InfrastructureElement.LIGHTING.value,
                condition="Fair",
                cmf=1.0,
                confidence_interval=(0.95, 1.05),
                description="Adequate lighting (10-20 lux)",
                typical_cost_per_km=50000,
                implementation_time_months=2
            ),
            InfrastructureMetric(
                element=InfrastructureElement.LIGHTING.value,
                condition="Poor",
                cmf=1.45,
                confidence_interval=(1.32, 1.58),
                description="Inadequate or no lighting (<10 lux)",
                typical_cost_per_km=0,
                implementation_time_months=0
            ),
            # Signage
            InfrastructureMetric(
                element=InfrastructureElement.SIGNAGE.value,
                condition="Good",
                cmf=0.90,
                confidence_interval=(0.83, 0.97),
                description="Clear, visible, and well-maintained signs",
                typical_cost_per_km=12000,
                implementation_time_months=1
            ),
            InfrastructureMetric(
                element=InfrastructureElement.SIGNAGE.value,
                condition="Fair",
                cmf=1.0,
                confidence_interval=(0.95, 1.05),
                description="Visible signs with moderate wear",
                typical_cost_per_km=6000,
                implementation_time_months=1
            ),
            InfrastructureMetric(
                element=InfrastructureElement.SIGNAGE.value,
                condition="Poor",
                cmf=1.18,
                confidence_interval=(1.06, 1.30),
                description="Faded, obscured, or missing signs",
                typical_cost_per_km=0,
                implementation_time_months=0
            ),
            # Intersection Design
            InfrastructureMetric(
                element=InfrastructureElement.INTERSECTION_DESIGN.value,
                condition="Good",
                cmf=0.82,
                confidence_interval=(0.74, 0.90),
                description="Modern roundabout or signal-controlled intersection",
                typical_cost_per_km=250000,
                implementation_time_months=6
            ),
            InfrastructureMetric(
                element=InfrastructureElement.INTERSECTION_DESIGN.value,
                condition="Fair",
                cmf=1.0,
                confidence_interval=(0.95, 1.05),
                description="Standard intersection with basic signals",
                typical_cost_per_km=125000,
                implementation_time_months=3
            ),
            InfrastructureMetric(
                element=InfrastructureElement.INTERSECTION_DESIGN.value,
                condition="Poor",
                cmf=1.40,
                confidence_interval=(1.27, 1.53),
                description="Uncontrolled or poorly designed intersection",
                typical_cost_per_km=0,
                implementation_time_months=0
            ),
        ]

    def get_element_metrics(self, element: str) -> List[InfrastructureMetric]:
        """Retrieve all metrics for a specific infrastructure element."""
        return [m for m in self.metrics if m.element == element]

    def calculate_crash_reduction(
        self,
        baseline_cmf: float,
        improved_cmf: float,
        baseline_crashes: float = None
    ) -> Dict:
        """
        Calculate the crash reduction from improving infrastructure.
        
        Args:
            baseline_cmf: Current CMF value
            improved_cmf: CMF value after improvement
            baseline_crashes: Number of baseline crashes (uses default if None)
        
        Returns:
            Dictionary with crash reduction metrics
        """
        if baseline_crashes is None:
            baseline_crashes = self.baseline_crashes_per_year

        baseline_expected = baseline_crashes * baseline_cmf
        improved_expected = baseline_crashes * improved_cmf
        crash_reduction = baseline_expected - improved_expected
        reduction_percentage = (crash_reduction / baseline_expected) * 100 if baseline_expected > 0 else 0

        return {
            "baseline_expected_crashes": round(baseline_expected, 2),
            "improved_expected_crashes": round(improved_expected, 2),
            "absolute_reduction": round(crash_reduction, 2),
            "percentage_reduction": round(reduction_percentage, 2)
        }

    def compare_elements(self, condition: str = "Good") -> List[Dict]:
        """
        Compare all infrastructure elements at a given condition level.
        
        Args:
            condition: "Good", "Fair", or "Poor"
        
        Returns:
            List of comparison data sorted by CMF (best to worst)
        """
        comparison = []
        for metric in self.metrics:
            if metric.condition == condition:
                crash_reduction = self.calculate_crash_reduction(1.0, metric.cmf)
                comparison.append({
                    "element": metric.element,
                    "condition": metric.condition,
                    "cmf": metric.cmf,
                    "confidence_interval": metric.confidence_interval,
                    "description": metric.description,
                    "cost_per_km": metric.typical_cost_per_km,
                    "implementation_months": metric.implementation_time_months,
                    "crash_reduction_percentage": crash_reduction["percentage_reduction"],
                    "cost_effectiveness_ratio": (
                        crash_reduction["percentage_reduction"] / metric.typical_cost_per_km
                        if metric.typical_cost_per_km > 0 else 0
                    )
                })

        # Sort by CMF (lower is better)
        return sorted(comparison, key=lambda x: x["cmf"])

    def analyze_road_network(self, road_segments: List[Dict]) -> Dict:
        """
        Analyze a network of road segments with mixed conditions.
        
        Args:
            road_segments: List of dicts with 'element', 'condition', 'length_km'
        
        Returns:
            Comprehensive analysis of the network
        """
        total_crashes = 0
        total_cost_to_improve = 0
        total_improvement_months = 0
        element_summary = {}

        for segment in road_segments:
            element = segment["element"]
            condition = segment["condition"]
            length = segment["length_km"]

            # Find matching metric
            metric = next(
                (m for m in self.metrics if m.element == element and m.condition == condition),
                None
            )

            if metric:
                segment_crashes = self.baseline_crashes_per_year * metric.cmf * (length / 100)
                total_crashes += segment_crashes

                segment_cost = metric.typical_cost_per_km * length
                total_cost_to_improve += segment_cost
                total_improvement_months = max(total_improvement_months, metric.implementation_time_months)

                if element not in element_summary:
                    element_summary[element] = {
                        "total_length_km": 0,
                        "average_cmf": 0,
                        "conditions": {}
                    }

                element_summary[element]["total_length_km"] += length
                if condition not in element_summary[element]["conditions"]:
                    element_summary[element]["conditions"][condition] = 0
                element_summary[element]["conditions"][condition] += length

        # Calculate average CMF for each element
        for element, summary in element_summary.items():
            cmfs = []
            for condition, length in summary["conditions"].items():
                metric = next(
                    (m for m in self.metrics if m.element == element and m.condition == condition),
                    None
                )
                if metric:
                    cmfs.extend([metric.cmf] * int(length))
            summary["average_cmf"] = statistics.mean(cmfs) if cmfs else 1.0

        return {
            "total_network_length_km": sum(s["length_km"] for s in road_segments),
            "estimated_annual_crashes": round(total_crashes, 2),
            "total_improvement_cost_usd": round(total_cost_to_improve, 2),
            "estimated_implementation_months": total_improvement_months,
            "element_summary": element_summary
        }

    def generate_improvement_recommendations(self, road_segments: List[Dict], budget: float) -> List[Dict]:
        """
        Generate prioritized improvement recommendations within budget.
        
        Args:
            road_segments: List of road segments with conditions
            budget: Available budget in USD
        
        Returns:
            Prioritized list of improvements
        """
        improvements = []

        for segment in road_segments:
            element = segment["element"]
            condition = segment["condition"]
            length = segment["length_km"]

            # Find the good condition metric for this element
            good_metric = next(
                (m for m in self.metrics if m.element == element and m.condition == "Good"),
                None
            )
            current_metric = next(
                (m for m in self.metrics if m.element == element and m.condition == condition),
                None
            )

            if good_metric and current_metric and condition != "Good":
                improvement_cost = good_metric.typical_cost_per_km * length
                crash_reduction = self.calculate_crash_reduction(
                    current_metric.cmf,
                    good_metric.cmf,
                    self.baseline_crashes_per_year * (length / 100)
                )

                improvements.append({
                    "element": element,
                    "current_condition": condition,
                    "target_condition": "Good",
                    "length_km": length,
                    "improvement_cost": improvement_cost,
                    "crash_reduction_percentage": crash_reduction["percentage_reduction"],
                    "crashes_prevented_annually": crash_reduction["absolute_reduction"],
                    "cost_per_crash_prevented": (
                        improvement_cost / crash_reduction["absolute_reduction"]
                        if crash_reduction["absolute_reduction"] > 0 else float('inf')
                    ),
                    "implementation_months": good_metric.implementation_time_months
                })

        # Sort by cost-effectiveness (crashes prevented per dollar)
        improvements.sort(
            key=lambda x: x["crash_reduction_percentage"] / x["improvement_cost"]
            if x["improvement_cost"] > 0 else 0,
            reverse=True
        )

        # Apply budget constraint
        remaining_budget = budget
        selected_improvements = []
        for improvement in improvements:
            if remaining_budget >= improvement["improvement_cost"]:
                selected_improvements.append(improvement)
                remaining_budget -= improvement["improvement_cost"]

        return selected_improvements

    def export_analysis_json(self, analysis_data: Dict) -> str:
        """Export analysis results as JSON string."""
        return json.dumps(analysis_data, indent=2, default=str)


def main():
    """Example usage of the Road Safety Analyzer."""
    analyzer = RoadSafetyAnalyzer()

    # Example 1: Compare all elements at "Good" condition
    print("=" * 70)
    print("COMPARATIVE ANALYSIS: Infrastructure Elements at 'Good' Condition")
    print("=" * 70)
    comparison = analyzer.compare_elements("Good")
    for item in comparison:
        print(f"\n{item['element']}")
        print(f"  CMF: {item['cmf']} (95% CI: {item['confidence_interval']})")
        print(f"  Crash Reduction: {item['crash_reduction_percentage']:.1f}%")
        print(f"  Cost per km: ${item['cost_per_km']:,.0f}")
        print(f"  Implementation: {item['implementation_months']} months")

    # Example 2: Analyze a sample road network
    print("\n" + "=" * 70)
    print("ROAD NETWORK ANALYSIS")
    print("=" * 70)
    
    sample_network = [
        {"element": "Pavement Quality", "condition": "Good", "length_km": 50},
        {"element": "Lane Markings", "condition": "Fair", "length_km": 30},
        {"element": "Guardrails", "condition": "Poor", "length_km": 20},
        {"element": "Street Lighting", "condition": "Good", "length_km": 40},
        {"element": "Signage", "condition": "Fair", "length_km": 35},
        {"element": "Intersection Design", "condition": "Fair", "length_km": 25},
    ]

    network_analysis = analyzer.analyze_road_network(sample_network)
    print(f"\nTotal Network Length: {network_analysis['total_network_length_km']} km")
    print(f"Estimated Annual Crashes: {network_analysis['estimated_annual_crashes']:.1f}")
    print(f"Total Improvement Cost: ${network_analysis['total_improvement_cost_usd']:,.0f}")
    print(f"Implementation Timeline: {network_analysis['estimated_implementation_months']} months")

    # Example 3: Generate improvement recommendations
    print("\n" + "=" * 70)
    print("IMPROVEMENT RECOMMENDATIONS (Budget: $500,000)")
    print("=" * 70)
    
    recommendations = analyzer.generate_improvement_recommendations(sample_network, 500000)
    for i, rec in enumerate(recommendations, 1):
        print(f"\n{i}. {rec['element']}")
        print(f"   Length: {rec['length_km']} km | Cost: ${rec['improvement_cost']:,.0f}")
        print(f"   Crashes Prevented: {rec['crashes_prevented_annually']:.1f}/year")
        print(f"   Cost per Crash Prevented: ${rec['cost_per_crash_prevented']:,.0f}")


if __name__ == "__main__":
    main()
