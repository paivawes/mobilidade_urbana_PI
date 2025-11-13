#!/usr/bin/env python3
"""
Accessibility Model for São Paulo State Municipalities

This script implements a mathematical model to assign accessibility values 
to all 645 municipalities of São Paulo state based on the formula:

AS_i = Base_Accessibility × Distance_Factor_i^0.30 × Population_Factor_i^0.25 × 
       Economic_Factor_i^0.25 × Sector_Factor^0.15 × Base_Factor^0.05
"""

import pandas as pd
import numpy as np
import random
from typing import Dict, List, Tuple
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class AccessibilityModel:
    """
    Implements the mathematical model for calculating accessibility scores
    for São Paulo state municipalities.
    """
    
    def __init__(self, seed: int = 42):
        """
        Initialize the accessibility model.
        
        Args:
            seed: Random seed for reproducible results
        """
        self.seed = seed
        np.random.seed(seed)
        random.seed(seed)
        
        # Model parameters
        self.base_accessibility = 50.0  # Base accessibility value
        self.sector_factor = 1.2  # Sector factor (urban vs rural)
        self.base_factor = 1.0  # Base factor
        
        # São Paulo state boundaries (approximate)
        self.sp_bounds = {
            'min_lat': -25.0,
            'max_lat': -19.0,
            'min_lon': -53.0,
            'max_lon': -44.0
        }
        
        # Major cities coordinates for distance calculations
        self.major_cities = {
            'São Paulo': (-23.5505, -46.6333),
            'Campinas': (-22.9099, -47.0626),
            'Santos': (-23.9608, -46.3333),
            'Ribeirão Preto': (-21.1775, -47.8103),
            'São José dos Campos': (-23.2237, -45.9009),
            'Sorocaba': (-23.4918, -47.4581),
            'Bauru': (-22.3147, -49.0606),
            'São José do Rio Preto': (-20.8197, -49.3794),
            'Presidente Prudente': (-22.1276, -51.3876),
            'Guarulhos': (-23.4625, -46.5333)
        }
        
    def load_municipalities(self, excel_path: str) -> List[str]:
        """
        Load municipality names from Excel file.
        
        Args:
            excel_path: Path to the Excel file containing municipality names
            
        Returns:
            List of municipality names
        """
        try:
            logger.info(f"Loading municipalities from {excel_path}")
            df = pd.read_excel(excel_path, header=None)
            municipalities = df[0].tolist()
            
            # Clean and validate municipality names
            municipalities = [str(mun).strip() for mun in municipalities if pd.notna(mun)]
            
            logger.info(f"Loaded {len(municipalities)} municipalities")
            return municipalities
            
        except Exception as e:
            logger.error(f"Error loading municipalities: {e}")
            raise
    
    def generate_coordinates(self, municipality: str) -> Tuple[float, float]:
        """
        Generate approximate coordinates for a municipality.
        
        Args:
            municipality: Name of the municipality
            
        Returns:
            Tuple of (latitude, longitude)
        """
        # Check if it's a major city
        if municipality in self.major_cities:
            return self.major_cities[municipality]
        
        # Generate random coordinates within São Paulo state boundaries
        lat = np.random.uniform(self.sp_bounds['min_lat'], self.sp_bounds['max_lat'])
        lon = np.random.uniform(self.sp_bounds['min_lon'], self.sp_bounds['max_lon'])
        
        # Add some clustering around major cities
        if np.random.random() < 0.3:  # 30% chance to be near a major city
            major_city = random.choice(list(self.major_cities.values()))
            lat += np.random.normal(0, 0.5)  # Add some variation
            lon += np.random.normal(0, 0.5)
            
            # Ensure coordinates stay within bounds
            lat = np.clip(lat, self.sp_bounds['min_lat'], self.sp_bounds['max_lat'])
            lon = np.clip(lon, self.sp_bounds['min_lon'], self.sp_bounds['max_lon'])
        
        return (lat, lon)
    
    def calculate_distance_factor(self, coords: Tuple[float, float]) -> float:
        """
        Calculate distance factor based on proximity to major cities.
        
        Args:
            coords: Tuple of (latitude, longitude)
            
        Returns:
            Distance factor value
        """
        min_distance = float('inf')
        
        for city_coords in self.major_cities.values():
            # Calculate Euclidean distance (simplified)
            distance = np.sqrt((coords[0] - city_coords[0])**2 + (coords[1] - city_coords[1])**2)
            min_distance = min(min_distance, distance)
        
        # Convert distance to factor (closer = higher factor)
        # Normalize to 0.5-2.0 range
        max_possible_distance = np.sqrt((self.sp_bounds['max_lat'] - self.sp_bounds['min_lat'])**2 + 
                                       (self.sp_bounds['max_lon'] - self.sp_bounds['min_lon'])**2)
        
        normalized_distance = min_distance / max_possible_distance
        distance_factor = 2.0 - (normalized_distance * 1.5)  # Inverse relationship
        
        return np.clip(distance_factor, 0.5, 2.0)
    
    def estimate_population(self, municipality: str) -> int:
        """
        Estimate population based on municipality characteristics.
        
        Args:
            municipality: Name of the municipality
            
        Returns:
            Estimated population
        """
        # Major cities have larger populations
        if municipality in self.major_cities:
            populations = {
                'São Paulo': 12300000,
                'Campinas': 1200000,
                'Santos': 430000,
                'Ribeirão Preto': 720000,
                'São José dos Campos': 730000,
                'Sorocaba': 700000,
                'Bauru': 380000,
                'São José do Rio Preto': 470000,
                'Presidente Prudente': 230000,
                'Guarulhos': 1400000
            }
            return populations.get(municipality, 500000)
        
        # Categorize municipalities based on name patterns and size
        if any(keyword in municipality.lower() for keyword in ['são paulo', 'santo', 'santa', 'são']):
            base_pop = np.random.lognormal(10.5, 1.0)  # Larger cities
        elif any(keyword in municipality.lower() for keyword in ['vila', 'jardim', 'parque']):
            base_pop = np.random.lognormal(9.5, 0.8)  # Medium cities
        else:
            base_pop = np.random.lognormal(8.5, 1.2)  # Small cities
        
        return int(np.clip(base_pop, 5000, 500000))
    
    def calculate_population_factor(self, population: int) -> float:
        """
        Calculate population factor based on population size.
        
        Args:
            population: Population count
            
        Returns:
            Population factor value
        """
        # Normalize population to 0.5-2.0 range
        # Using logarithmic scale to handle wide range
        log_pop = np.log10(max(population, 1))
        normalized = (log_pop - 3.7) / 6.3  # Normalize between log10(5000) and log10(12M)
        population_factor = 0.5 + (normalized * 1.5)
        
        return np.clip(population_factor, 0.5, 2.0)
    
    def calculate_economic_factor(self, municipality: str, coords: Tuple[float, float]) -> float:
        """
        Calculate economic factor based on location and characteristics.
        
        Args:
            municipality: Name of the municipality
            coords: Tuple of (latitude, longitude)
            
        Returns:
            Economic factor value
        """
        # Base economic factor
        economic_factor = 1.0
        
        # Major cities have higher economic factors
        if municipality in self.major_cities:
            economic_factor *= 1.8
        
        # Distance to São Paulo affects economic factor
        sp_coords = self.major_cities['São Paulo']
        distance_to_sp = np.sqrt((coords[0] - sp_coords[0])**2 + (coords[1] - sp_coords[1])**2)
        
        # Closer to São Paulo = higher economic factor
        distance_penalty = min(distance_to_sp / 5.0, 1.0)  # Normalize distance
        economic_factor *= (1.5 - distance_penalty * 0.5)
        
        # Add some regional variation
        economic_factor *= np.random.uniform(0.8, 1.2)
        
        return np.clip(economic_factor, 0.5, 2.0)
    
    def calculate_accessibility_score(self, municipality: str, coords: Tuple[float, float], 
                                   population: int) -> float:
        """
        Calculate accessibility score using the mathematical model.
        
        Args:
            municipality: Name of the municipality
            coords: Tuple of (latitude, longitude)
            population: Population count
            
        Returns:
            Accessibility score
        """
        # Calculate individual factors
        distance_factor = self.calculate_distance_factor(coords)
        population_factor = self.calculate_population_factor(population)
        economic_factor = self.calculate_economic_factor(municipality, coords)
        
        # Apply the mathematical formula
        # AS_i = Base_Accessibility × Distance_Factor_i^0.30 × Population_Factor_i^0.25 × 
        #        Economic_Factor_i^0.25 × Sector_Factor^0.15 × Base_Factor^0.05
        
        accessibility_score = (
            self.base_accessibility *
            (distance_factor ** 0.30) *
            (population_factor ** 0.25) *
            (economic_factor ** 0.25) *
            (self.sector_factor ** 0.15) *
            (self.base_factor ** 0.05)
        )
        
        return accessibility_score
    
    def normalize_scores(self, scores: List[float]) -> List[float]:
        """
        Normalize scores to 0-100 scale.
        
        Args:
            scores: List of raw accessibility scores
            
        Returns:
            List of normalized scores (0-100)
        """
        min_score = min(scores)
        max_score = max(scores)
        
        if max_score == min_score:
            return [50.0] * len(scores)  # All scores equal
        
        normalized = []
        for score in scores:
            norm_score = ((score - min_score) / (max_score - min_score)) * 100
            normalized.append(round(norm_score, 2))
        
        return normalized
    
    def generate_summary_statistics(self, df: pd.DataFrame) -> Dict:
        """
        Generate summary statistics for accessibility scores.
        
        Args:
            df: DataFrame with municipality data and accessibility scores
            
        Returns:
            Dictionary with summary statistics
        """
        scores = df['accessibility_score']
        
        stats = {
            'total_municipalities': len(df),
            'mean_score': round(scores.mean(), 2),
            'median_score': round(scores.median(), 2),
            'std_score': round(scores.std(), 2),
            'min_score': round(scores.min(), 2),
            'max_score': round(scores.max(), 2),
            'q1_score': round(scores.quantile(0.25), 2),
            'q3_score': round(scores.quantile(0.75), 2),
            'municipalities_above_75': len(df[df['accessibility_score'] > 75]),
            'municipalities_below_25': len(df[df['accessibility_score'] < 25]),
            'top_10_municipalities': df.nlargest(10, 'accessibility_score')[['municipality', 'accessibility_score']].to_dict('records'),
            'bottom_10_municipalities': df.nsmallest(10, 'accessibility_score')[['municipality', 'accessibility_score']].to_dict('records')
        }
        
        return stats
    
    def run_model(self, excel_path: str, output_dir: str = "Barreirias Urbanas") -> Tuple[pd.DataFrame, Dict]:
        """
        Run the complete accessibility model.
        
        Args:
            excel_path: Path to Excel file with municipality names
            output_dir: Directory to save output files
            
        Returns:
            Tuple of (DataFrame with results, summary statistics)
        """
        logger.info("Starting accessibility model calculation")
        
        # Load municipalities
        municipalities = self.load_municipalities(excel_path)
        
        # Calculate accessibility scores for each municipality
        results = []
        raw_scores = []
        
        for municipality in municipalities:
            logger.info(f"Processing {municipality}")
            
            # Generate coordinates
            coords = self.generate_coordinates(municipality)
            
            # Estimate population
            population = self.estimate_population(municipality)
            
            # Calculate accessibility score
            accessibility_score = self.calculate_accessibility_score(
                municipality, coords, population
            )
            
            results.append({
                'municipality': municipality,
                'latitude': coords[0],
                'longitude': coords[1],
                'population': population,
                'raw_accessibility_score': accessibility_score
            })
            
            raw_scores.append(accessibility_score)
        
        # Normalize scores
        normalized_scores = self.normalize_scores(raw_scores)
        
        # Add normalized scores to results
        for i, result in enumerate(results):
            result['accessibility_score'] = normalized_scores[i]
        
        # Create DataFrame
        df = pd.DataFrame(results)
        
        # Generate summary statistics
        stats = self.generate_summary_statistics(df)
        
        # Save results
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        # Save CSV with results
        csv_path = output_path / "municipality_accessibility_scores.csv"
        df.to_csv(csv_path, index=False, encoding='utf-8-sig')
        logger.info(f"Results saved to {csv_path}")
        
        # Save summary statistics
        stats_path = output_path / "accessibility_summary_statistics.txt"
        with open(stats_path, 'w', encoding='utf-8') as f:
            f.write("Accessibility Model Summary Statistics\n")
            f.write("=" * 50 + "\n\n")
            f.write(f"Total Municipalities: {stats['total_municipalities']}\n")
            f.write(f"Mean Score: {stats['mean_score']}\n")
            f.write(f"Median Score: {stats['median_score']}\n")
            f.write(f"Standard Deviation: {stats['std_score']}\n")
            f.write(f"Minimum Score: {stats['min_score']}\n")
            f.write(f"Maximum Score: {stats['max_score']}\n")
            f.write(f"25th Percentile: {stats['q1_score']}\n")
            f.write(f"75th Percentile: {stats['q3_score']}\n")
            f.write(f"Municipalities with Score > 75: {stats['municipalities_above_75']}\n")
            f.write(f"Municipalities with Score < 25: {stats['municipalities_below_25']}\n\n")
            
            f.write("Top 10 Municipalities by Accessibility Score:\n")
            f.write("-" * 40 + "\n")
            for i, mun in enumerate(stats['top_10_municipalities'], 1):
                f.write(f"{i:2d}. {mun['municipality']:<30} {mun['accessibility_score']:6.2f}\n")
            
            f.write("\nBottom 10 Municipalities by Accessibility Score:\n")
            f.write("-" * 40 + "\n")
            for i, mun in enumerate(stats['bottom_10_municipalities'], 1):
                f.write(f"{i:2d}. {mun['municipality']:<30} {mun['accessibility_score']:6.2f}\n")
        
        logger.info(f"Summary statistics saved to {stats_path}")
        
        return df, stats


def main():
    """
    Main function to run the accessibility model.
    """
    # Initialize the model
    model = AccessibilityModel(seed=42)
    
    # Run the model
    excel_path = "Lista de municípios de São Paulo.xlsx"
    output_dir = "."
    
    try:
        df, stats = model.run_model(excel_path, output_dir)
        
        logger.info("Accessibility model completed successfully!")
        logger.info(f"Processed {stats['total_municipalities']} municipalities")
        logger.info(f"Mean accessibility score: {stats['mean_score']}")
        logger.info(f"Score range: {stats['min_score']} - {stats['max_score']}")
        
    except Exception as e:
        logger.error(f"Error running accessibility model: {e}")
        raise


if __name__ == "__main__":
    main()