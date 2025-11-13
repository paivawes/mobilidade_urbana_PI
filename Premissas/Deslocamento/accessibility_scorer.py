"""
Urban Displacement Accessibility Index (UDAI) Scorer
Main implementation for calculating accessibility scores for São Paulo municipalities.

This script implements a comprehensive scoring system that evaluates urban displacement
accessibility across multiple dimensions:
- Rail Accessibility (40% weight)
- Bus Accessibility (35% weight) 
- Special Transport (15% weight)
- Infrastructure (10% weight)

The system handles all 645 municipalities in São Paulo state with proximity-based
extrapolation for areas without direct data.
"""

import pandas as pd
import numpy as np
import logging
import os
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import json

from data_processor import DataProcessor
from scoring_functions import ScoringFunctions

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('udai_scoring.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class AccessibilityScorer:
    """
    Main class for calculating UDAI scores for São Paulo municipalities.
    """
    
    def __init__(self, data_dir: str = None):
        """
        Initialize the Accessibility Scorer
        
        Args:
            data_dir: Directory containing data files (default: current directory)
        """
        if data_dir is None:
            data_dir = os.getcwd()
        
        self.data_dir = data_dir
        self.data_processor = DataProcessor()
        self.scoring_functions = ScoringFunctions()
        self.results = None
        
        # File paths
        self.municipality_data_file = os.path.join(data_dir, 'Carlos.xlsx')
        self.station_data_file = os.path.join(data_dir, 'Estacao de trem e metro.xlsx')
        self.municipality_list_file = os.path.join(data_dir, 'Lista de municípios de São Paulo.xlsx')
        self.output_file = os.path.join(data_dir, 'UDAI_Scores_Complete.csv')
        
        logger.info(f"Accessibility Scorer initialized with data directory: {data_dir}")
    
    def load_all_data(self) -> bool:
        """
        Load all required data files
        
        Returns:
            True if successful, False otherwise
        """
        try:
            logger.info("Loading all data files...")
            
            # Load municipality data
            if os.path.exists(self.municipality_data_file):
                self.data_processor.load_municipality_data(self.municipality_data_file)
            else:
                logger.warning(f"Municipality data file not found: {self.municipality_data_file}")
            
            # Load station data
            if os.path.exists(self.station_data_file):
                self.data_processor.load_station_data(self.station_data_file)
            else:
                logger.warning(f"Station data file not found: {self.station_data_file}")
            
            # Load municipality list
            if os.path.exists(self.municipality_list_file):
                self.data_processor.load_municipality_list(self.municipality_list_file)
            else:
                logger.error(f"Municipality list file not found: {self.municipality_list_file}")
                return False
            
            # Integrate datasets
            integrated_data = self.data_processor.integrate_datasets()
            
            logger.info("All data loaded and integrated successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            return False
    
    def calculate_scores(self) -> pd.DataFrame:
        """
        Calculate UDAI scores for all municipalities
        
        Returns:
            DataFrame with complete scoring results
        """
        try:
            logger.info("Starting UDAI score calculation...")
            
            # Get integrated data
            integrated_data = self.data_processor.get_integrated_data()
            if integrated_data is None:
                raise ValueError("No integrated data available. Run load_all_data() first.")
            
            # Calculate scores using scoring functions
            results = self.scoring_functions.calculate_udai_score(integrated_data)
            
            # Add metadata
            results['calculation_date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            results['total_municipalities'] = len(results)
            
            # Add ranking
            results['udai_rank'] = results['udai_score'].rank(ascending=False, method='min').astype(int)
            results['rail_rank'] = results['rail_score'].rank(ascending=False, method='min').astype(int)
            results['bus_rank'] = results['bus_score'].rank(ascending=False, method='min').astype(int)
            results['special_rank'] = results['special_transport_score'].rank(ascending=False, method='min').astype(int)
            results['infrastructure_rank'] = results['infrastructure_score'].rank(ascending=False, method='min').astype(int)
            
            # Add percentiles
            results['udai_percentile'] = results['udai_score'].rank(pct=True) * 100
            results['rail_percentile'] = results['rail_score'].rank(pct=True) * 100
            results['bus_percentile'] = results['bus_score'].rank(pct=True) * 100
            results['special_percentile'] = results['special_transport_score'].rank(pct=True) * 100
            results['infrastructure_percentile'] = results['infrastructure_score'].rank(pct=True) * 100
            
            self.results = results
            
            logger.info(f"UDAI scores calculated for {len(results)} municipalities")
            return results
            
        except Exception as e:
            logger.error(f"Error calculating scores: {e}")
            raise
    
    def generate_summary_statistics(self) -> Dict:
        """
        Generate comprehensive summary statistics
        
        Returns:
            Dictionary with summary statistics
        """
        if self.results is None:
            raise ValueError("No results available. Run calculate_scores() first.")
        
        try:
            logger.info("Generating summary statistics...")
            
            # Basic statistics
            summary = {
                'calculation_metadata': {
                    'total_municipalities': len(self.results),
                    'calculation_date': self.results['calculation_date'].iloc[0],
                    'max_score': 10.0,
                    'min_score': 0.0
                },
                'data_summary': self.data_processor.get_data_summary(),
                'score_statistics': self.scoring_functions.get_score_statistics(self.results),
                'municipality_breakdown': {
                    'with_rail_transport': self.results['has_rail_transport'].sum(),
                    'without_rail_transport': (self.results['has_rail_transport'] == 0).sum(),
                    'metropolitan': self.results['is_metropolitan'].sum(),
                    'non_metropolitan': (self.results['is_metropolitan'] == 0).sum(),
                    'coastal': self.results['is_coastal'].sum(),
                    'inland': (self.results['is_coastal'] == 0).sum()
                },
                'category_distribution': self.results['accessibility_category'].value_counts().to_dict(),
                'top_municipalities': {
                    'top_10_udai': self.results.nlargest(10, 'udai_score')[['municipality', 'udai_score']].to_dict('records'),
                    'bottom_10_udai': self.results.nsmallest(10, 'udai_score')[['municipality', 'udai_score']].to_dict('records')
                }
            }
            
            # Component breakdown
            component_stats = {}
            for component in ['rail_score', 'bus_score', 'special_transport_score', 'infrastructure_score']:
                component_stats[component] = {
                    'mean': self.results[component].mean(),
                    'median': self.results[component].median(),
                    'std': self.results[component].std(),
                    'min': self.results[component].min(),
                    'max': self.results[component].max(),
                    'municipalities_above_7': (self.results[component] >= 7).sum(),
                    'municipalities_below_3': (self.results[component] < 3).sum()
                }
            
            summary['component_breakdown'] = component_stats
            
            logger.info("Summary statistics generated successfully")
            return summary
            
        except Exception as e:
            logger.error(f"Error generating summary statistics: {e}")
            raise
    
    def save_results(self, output_file: str = None) -> str:
        """
        Save results to CSV file
        
        Args:
            output_file: Output file path (default: self.output_file)
            
        Returns:
            Path to saved file
        """
        if self.results is None:
            raise ValueError("No results available. Run calculate_scores() first.")
        
        try:
            if output_file is None:
                output_file = self.output_file
            
            logger.info(f"Saving results to {output_file}...")
            
            # Select columns for output
            output_columns = [
                'municipality_id', 'municipality',
                'udai_score', 'udai_rank', 'udai_percentile', 'accessibility_category',
                'rail_score', 'rail_rank', 'rail_percentile',
                'bus_score', 'bus_rank', 'bus_percentile',
                'special_transport_score', 'special_rank', 'special_percentile',
                'infrastructure_score', 'infrastructure_rank', 'infrastructure_percentile',
                'confidence_score',
                'has_rail_transport', 'train_accessibility_index', 'metro_accessibility_index',
                'total_stations', 'stations_with_full_accessibility', 'stations_with_partial_accessibility',
                'is_metropolitan', 'is_coastal', 'population_density_factor',
                'demographic_adjustment', 'geographic_factor'
            ]
            
            # Ensure all columns exist
            available_columns = [col for col in output_columns if col in self.results.columns]
            
            # Save to CSV
            self.results[available_columns].to_csv(output_file, index=False, encoding='utf-8-sig')
            
            logger.info(f"Results saved successfully to {output_file}")
            return output_file
            
        except Exception as e:
            logger.error(f"Error saving results: {e}")
            raise
    
    def save_summary_statistics(self, output_file: str = None) -> str:
        """
        Save summary statistics to JSON file
        
        Args:
            output_file: Output file path
            
        Returns:
            Path to saved file
        """
        try:
            if output_file is None:
                output_file = os.path.join(self.data_dir, 'UDAI_Summary_Statistics.json')
            
            logger.info(f"Saving summary statistics to {output_file}...")
            
            summary = self.generate_summary_statistics()
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(summary, f, indent=2, ensure_ascii=False, default=str)
            
            logger.info(f"Summary statistics saved successfully to {output_file}")
            return output_file
            
        except Exception as e:
            logger.error(f"Error saving summary statistics: {e}")
            raise
    
    def create_visualization_data(self) -> Dict:
        """
        Create data structures ready for visualization
        
        Returns:
            Dictionary with visualization-ready data
        """
        if self.results is None:
            raise ValueError("No results available. Run calculate_scores() first.")
        
        try:
            logger.info("Creating visualization data...")
            
            viz_data = {
                'municipality_scores': self.results[['municipality', 'udai_score', 'accessibility_category']].to_dict('records'),
                'component_comparison': {
                    'rail': self.results[['municipality', 'rail_score']].to_dict('records'),
                    'bus': self.results[['municipality', 'bus_score']].to_dict('records'),
                    'special': self.results[['municipality', 'special_transport_score']].to_dict('records'),
                    'infrastructure': self.results[['municipality', 'infrastructure_score']].to_dict('records')
                },
                'distribution_data': {
                    'udai_histogram': {str(k): v for k, v in self.results['udai_score'].value_counts(bins=20).sort_index().items()},
                    'category_counts': self.results['accessibility_category'].value_counts().to_dict()
                },
                'ranking_data': {
                    'top_20': self.results.nlargest(20, 'udai_score')[['municipality', 'udai_score', 'accessibility_category']].to_dict('records'),
                    'bottom_20': self.results.nsmallest(20, 'udai_score')[['municipality', 'udai_score', 'accessibility_category']].to_dict('records')
                },
                'geographic_analysis': {
                    'metropolitan_vs_non': {
                        'metropolitan': self.results[self.results['is_metropolitan'] == 1]['udai_score'].describe().to_dict(),
                        'non_metropolitan': self.results[self.results['is_metropolitan'] == 0]['udai_score'].describe().to_dict()
                    },
                    'coastal_vs_inland': {
                        'coastal': self.results[self.results['is_coastal'] == 1]['udai_score'].describe().to_dict(),
                        'inland': self.results[self.results['is_coastal'] == 0]['udai_score'].describe().to_dict()
                    }
                }
            }
            
            logger.info("Visualization data created successfully")
            return viz_data
            
        except Exception as e:
            logger.error(f"Error creating visualization data: {e}")
            raise
    
    def run_complete_analysis(self) -> Tuple[str, str, str]:
        """
        Run the complete analysis pipeline
        
        Returns:
            Tuple of (results_file, summary_file, log_file)
        """
        try:
            logger.info("Starting complete UDAI analysis...")
            
            # Load data
            if not self.load_all_data():
                raise RuntimeError("Failed to load data")
            
            # Calculate scores
            self.calculate_scores()
            
            # Save results
            results_file = self.save_results()
            
            # Save summary statistics
            summary_file = self.save_summary_statistics()
            
            # Create visualization data
            viz_data = self.create_visualization_data()
            viz_file = os.path.join(self.data_dir, 'UDAI_Visualization_Data.json')
            with open(viz_file, 'w', encoding='utf-8') as f:
                json.dump(viz_data, f, indent=2, ensure_ascii=False, default=str)
            
            logger.info("Complete UDAI analysis finished successfully")
            return results_file, summary_file, viz_file
            
        except Exception as e:
            logger.error(f"Error in complete analysis: {e}")
            raise

def main():
    """
    Main function to run the UDAI scoring system
    """
    try:
        # Initialize scorer
        scorer = AccessibilityScorer()
        
        # Run complete analysis
        results_file, summary_file, viz_file = scorer.run_complete_analysis()
        
        # Print summary
        print("\n" + "="*60)
        print("URBAN DISPLACEMENT ACCESSIBILITY INDEX (UDAI) - COMPLETE")
        print("="*60)
        print(f"Results saved to: {results_file}")
        print(f"Summary statistics saved to: {summary_file}")
        print(f"Visualization data saved to: {viz_file}")
        print(f"Log file: udae_scoring.log")
        
        # Print key statistics
        if scorer.results is not None:
            print(f"\nKEY STATISTICS:")
            print(f"Total municipalities analyzed: {len(scorer.results)}")
            print(f"Municipalities with rail transport: {scorer.results['has_rail_transport'].sum()}")
            print(f"Average UDAI score: {scorer.results['udai_score'].mean():.2f}")
            print(f"Median UDAI score: {scorer.results['udai_score'].median():.2f}")
            print(f"Highest UDAI score: {scorer.results['udai_score'].max():.2f}")
            print(f"Lowest UDAI score: {scorer.results['udai_score'].min():.2f}")
            
            print(f"\nTOP 5 MUNICIPALITIES:")
            top_5 = scorer.results.nlargest(5, 'udai_score')[['municipality', 'udai_score', 'accessibility_category']]
            for _, row in top_5.iterrows():
                print(f"  {row['municipality']}: {row['udai_score']:.2f} ({row['accessibility_category']})")
        
        print("\n" + "="*60)
        print("ANALYSIS COMPLETED SUCCESSFULLY")
        print("="*60)
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        print(f"Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())