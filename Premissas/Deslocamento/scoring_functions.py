"""
Scoring Functions for Urban Displacement Accessibility Index (UDAI)
Implements the mathematical scoring system for accessibility components.
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
import logging

logger = logging.getLogger(__name__)

class ScoringFunctions:
    """
    Implements mathematical functions for calculating UDAI scores.
    """
    
    def __init__(self):
        self.weights = {
            'rail_accessibility': 0.40,
            'bus_accessibility': 0.35,
            'special_transport': 0.15,
            'infrastructure': 0.10
        }
        
        # Scoring parameters
        self.max_score = 10.0
        self.min_score = 0.0
        
    def calculate_rail_accessibility_score(self, df: pd.DataFrame) -> pd.Series:
        """
        Calculate rail accessibility score (0-10 scale)
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            Series with rail accessibility scores
        """
        try:
            logger.info("Calculating rail accessibility scores...")
            
            # Base score from existing rail infrastructure
            base_score = (df['train_accessibility_index'] + df['metro_accessibility_index']) * 5.0
            
            # Station density bonus
            station_density_score = np.minimum(df['total_stations'] * 0.5, 3.0)
            
            # Station quality bonus
            if 'average_station_score' in df.columns:
                quality_score = df['average_station_score'] * 2.0
            else:
                quality_score = 0
            
            # Proximity-based extrapolation for municipalities without rail
            proximity_score = self._calculate_proximity_based_rail_score(df)
            
            # Combine scores
            rail_score = base_score + station_density_score + quality_score + proximity_score
            
            # Apply hierarchical fallback system
            rail_score = self._apply_hierarchical_fallback(df, rail_score, 'rail')
            
            # Normalize to 0-10 scale
            rail_score = np.clip(rail_score, self.min_score, self.max_score)
            
            logger.info(f"Rail accessibility scores calculated. Mean: {rail_score.mean():.2f}")
            return rail_score
            
        except Exception as e:
            logger.error(f"Error calculating rail accessibility score: {e}")
            return pd.Series(0, index=df.index)
    
    def calculate_bus_accessibility_score(self, df: pd.DataFrame) -> pd.Series:
        """
        Calculate bus accessibility score (0-10 scale)
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            Series with bus accessibility scores
        """
        try:
            logger.info("Calculating bus accessibility scores...")
            
            # Base score from metropolitan status and population density
            base_score = np.where(df['is_metropolitan'] == 1, 6.0, 3.0)
            base_score = base_score * df['population_density_factor']
            
            # Rail integration bonus (municipalities with rail tend to have better bus integration)
            rail_integration_bonus = df['has_rail_transport'] * 2.0
            
            # Geographic adjustment
            geographic_adjustment = np.where(df['is_coastal'] == 1, -0.5, 0)
            
            # Proximity-based score for bus accessibility
            proximity_score = self._calculate_proximity_based_bus_score(df)
            
            # Combine scores
            bus_score = base_score + rail_integration_bonus + geographic_adjustment + proximity_score
            
            # Apply hierarchical fallback system
            bus_score = self._apply_hierarchical_fallback(df, bus_score, 'bus')
            
            # Normalize to 0-10 scale
            bus_score = np.clip(bus_score, self.min_score, self.max_score)
            
            logger.info(f"Bus accessibility scores calculated. Mean: {bus_score.mean():.2f}")
            return bus_score
            
        except Exception as e:
            logger.error(f"Error calculating bus accessibility score: {e}")
            return pd.Series(0, index=df.index)
    
    def calculate_special_transport_score(self, df: pd.DataFrame) -> pd.Series:
        """
        Calculate special transport accessibility score (0-10 scale)
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            Series with special transport scores
        """
        try:
            logger.info("Calculating special transport scores...")
            
            # Base score from metropolitan status
            base_score = np.where(df['is_metropolitan'] == 1, 5.0, 2.0)
            
            # Population density factor
            density_factor = df['population_density_factor']
            
            # Rail infrastructure bonus (stations with accessibility features)
            if 'stations_with_full_accessibility' in df.columns:
                accessibility_bonus = np.minimum(df['stations_with_full_accessibility'] * 0.5, 3.0)
            else:
                accessibility_bonus = 0
            
            # Geographic adjustment
            geographic_adjustment = np.where(df['is_coastal'] == 1, 0.5, 0)
            
            # Proximity-based score
            proximity_score = self._calculate_proximity_based_special_score(df)
            
            # Combine scores
            special_score = (base_score * density_factor + accessibility_bonus + 
                           geographic_adjustment + proximity_score)
            
            # Apply hierarchical fallback system
            special_score = self._apply_hierarchical_fallback(df, special_score, 'special')
            
            # Normalize to 0-10 scale
            special_score = np.clip(special_score, self.min_score, self.max_score)
            
            logger.info(f"Special transport scores calculated. Mean: {special_score.mean():.2f}")
            return special_score
            
        except Exception as e:
            logger.error(f"Error calculating special transport score: {e}")
            return pd.Series(0, index=df.index)
    
    def calculate_infrastructure_score(self, df: pd.DataFrame) -> pd.Series:
        """
        Calculate infrastructure accessibility score (0-10 scale)
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            Series with infrastructure scores
        """
        try:
            logger.info("Calculating infrastructure scores...")
            
            # Base score from metropolitan status
            base_score = np.where(df['is_metropolitan'] == 1, 4.0, 1.5)
            
            # Rail infrastructure bonus
            rail_infrastructure_bonus = df['has_rail_transport'] * 3.0
            
            # Station infrastructure quality
            if 'average_station_score' in df.columns:
                station_quality_bonus = df['average_station_score'] * 2.0
            else:
                station_quality_bonus = 0
            
            # Geographic factors
            coastal_bonus = np.where(df['is_coastal'] == 1, 1.0, 0)
            
            # Proximity-based score
            proximity_score = self._calculate_proximity_based_infrastructure_score(df)
            
            # Combine scores
            infrastructure_score = (base_score + rail_infrastructure_bonus + 
                                 station_quality_bonus + coastal_bonus + proximity_score)
            
            # Apply hierarchical fallback system
            infrastructure_score = self._apply_hierarchical_fallback(df, infrastructure_score, 'infrastructure')
            
            # Normalize to 0-10 scale
            infrastructure_score = np.clip(infrastructure_score, self.min_score, self.max_score)
            
            logger.info(f"Infrastructure scores calculated. Mean: {infrastructure_score.mean():.2f}")
            return infrastructure_score
            
        except Exception as e:
            logger.error(f"Error calculating infrastructure score: {e}")
            return pd.Series(0, index=df.index)
    
    def calculate_udai_score(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate the complete UDAI score using the formula:
        UDAI_i = (Rail_Score_i × 0.40) + (Bus_Score_i × 0.35) + 
                (Special_Transport_Score_i × 0.15) + (Infrastructure_Score_i × 0.10) × 
                Demographic_Adjustment_i × Geographic_Factor_i
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            DataFrame with all component scores and final UDAI scores
        """
        try:
            logger.info("Calculating complete UDAI scores...")
            
            result_df = df.copy()
            
            # Calculate component scores
            result_df['rail_score'] = self.calculate_rail_accessibility_score(df)
            result_df['bus_score'] = self.calculate_bus_accessibility_score(df)
            result_df['special_transport_score'] = self.calculate_special_transport_score(df)
            result_df['infrastructure_score'] = self.calculate_infrastructure_score(df)
            
            # Calculate weighted sum
            weighted_sum = (
                result_df['rail_score'] * self.weights['rail_accessibility'] +
                result_df['bus_score'] * self.weights['bus_accessibility'] +
                result_df['special_transport_score'] * self.weights['special_transport'] +
                result_df['infrastructure_score'] * self.weights['infrastructure']
            )
            
            # Apply adjustment factors
            result_df['udai_score'] = (weighted_sum * 
                                      df['demographic_adjustment'] * 
                                      df['geographic_factor'])
            
            # Normalize final score to 0-10 scale
            result_df['udai_score'] = np.clip(result_df['udai_score'], self.min_score, self.max_score)
            
            # Calculate confidence scores
            result_df['confidence_score'] = self._calculate_confidence_scores(df)
            
            # Add score categories
            result_df['accessibility_category'] = self._categorize_scores(result_df['udai_score'])
            
            logger.info(f"UDAI scores calculated. Mean: {result_df['udai_score'].mean():.2f}")
            return result_df
            
        except Exception as e:
            logger.error(f"Error calculating UDAI score: {e}")
            return df
    
    def _calculate_proximity_based_rail_score(self, df: pd.DataFrame) -> pd.Series:
        """
        Calculate proximity-based rail accessibility score for municipalities without rail
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            Series with proximity-based rail scores
        """
        # Simplified proximity calculation based on metropolitan status
        # In a real implementation, this would use actual geographic coordinates
        
        proximity_score = np.zeros(len(df))
        
        # Municipalities with rail transport get no proximity bonus
        has_rail = df['has_rail_transport'] == 1
        
        # Metropolitan municipalities without rail get proximity bonus
        metro_no_rail = (df['is_metropolitan'] == 1) & (df['has_rail_transport'] == 0)
        proximity_score[metro_no_rail] = 2.0
        
        # Non-metropolitan municipalities get smaller bonus
        non_metro_no_rail = (df['is_metropolitan'] == 0) & (df['has_rail_transport'] == 0)
        proximity_score[non_metro_no_rail] = 0.5
        
        return proximity_score
    
    def _calculate_proximity_based_bus_score(self, df: pd.DataFrame) -> pd.Series:
        """
        Calculate proximity-based bus accessibility score
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            Series with proximity-based bus scores
        """
        # Bus accessibility is generally available, but quality varies
        proximity_score = np.zeros(len(df))
        
        # Metropolitan areas have better bus connectivity
        proximity_score[df['is_metropolitan'] == 1] = 1.0
        
        # Areas near rail lines have better bus integration
        proximity_score[df['has_rail_transport'] == 1] = 0.5
        
        return proximity_score
    
    def _calculate_proximity_based_special_score(self, df: pd.DataFrame) -> pd.Series:
        """
        Calculate proximity-based special transport score
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            Series with proximity-based special transport scores
        """
        proximity_score = np.zeros(len(df))
        
        # Special transport is concentrated in metropolitan areas
        proximity_score[df['is_metropolitan'] == 1] = 1.5
        
        # Areas with accessible stations have better special transport
        if 'stations_with_full_accessibility' in df.columns:
            proximity_score[df['stations_with_full_accessibility'] > 0] = 1.0
        
        return proximity_score
    
    def _calculate_proximity_based_infrastructure_score(self, df: pd.DataFrame) -> pd.Series:
        """
        Calculate proximity-based infrastructure score
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            Series with proximity-based infrastructure scores
        """
        proximity_score = np.zeros(len(df))
        
        # Infrastructure quality correlates with metropolitan status
        proximity_score[df['is_metropolitan'] == 1] = 1.0
        
        # Areas with rail infrastructure have better overall infrastructure
        proximity_score[df['has_rail_transport'] == 1] = 0.8
        
        return proximity_score
    
    def _apply_hierarchical_fallback(self, df: pd.DataFrame, scores: pd.Series, 
                                   component_type: str) -> pd.Series:
        """
        Apply hierarchical fallback system for missing data
        
        Args:
            df: DataFrame with municipality data
            scores: Current scores
            component_type: Type of component ('rail', 'bus', 'special', 'infrastructure')
            
        Returns:
            Series with adjusted scores
        """
        # Level 1: Direct data (already applied)
        
        # Level 2: Metropolitan area average
        metro_mask = df['is_metropolitan'] == 1
        if metro_mask.sum() > 0:
            metro_avg = scores[metro_mask].mean()
            scores = scores.fillna(metro_avg)
        
        # Level 3: State average
        state_avg = scores.mean()
        scores = scores.fillna(state_avg)
        
        # Level 4: Minimum score
        scores = scores.fillna(self.min_score)
        
        # Level 5: Zero (should not reach here)
        scores = scores.fillna(0)
        
        return scores
    
    def _calculate_confidence_scores(self, df: pd.DataFrame) -> pd.Series:
        """
        Calculate confidence scores for data reliability
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            Series with confidence scores (0-1)
        """
        confidence = np.ones(len(df)) * 0.5  # Base confidence
        
        # Higher confidence for municipalities with direct data
        confidence[df['has_rail_transport'] == 1] += 0.3
        
        # Higher confidence for metropolitan areas
        confidence[df['is_metropolitan'] == 1] += 0.1
        
        # Higher confidence for municipalities with station data
        if 'total_stations' in df.columns:
            confidence[df['total_stations'] > 0] += 0.1
        
        # Clip to 0-1 range
        confidence = np.clip(confidence, 0.0, 1.0)
        
        return confidence
    
    def _categorize_scores(self, scores: pd.Series) -> pd.Series:
        """
        Categorize UDAI scores into accessibility levels
        
        Args:
            scores: Series with UDAI scores
            
        Returns:
            Series with accessibility categories
        """
        categories = pd.cut(scores, 
                           bins=[0, 2, 4, 6, 8, 10],
                           labels=['Very Low', 'Low', 'Medium', 'High', 'Very High'],
                           include_lowest=True)
        
        return categories
    
    def get_score_statistics(self, df: pd.DataFrame) -> Dict:
        """
        Get comprehensive statistics for all scores
        
        Args:
            df: DataFrame with calculated scores
            
        Returns:
            Dictionary with score statistics
        """
        score_columns = ['rail_score', 'bus_score', 'special_transport_score', 
                        'infrastructure_score', 'udai_score']
        
        stats = {}
        for col in score_columns:
            if col in df.columns:
                stats[col] = {
                    'mean': df[col].mean(),
                    'median': df[col].median(),
                    'std': df[col].std(),
                    'min': df[col].min(),
                    'max': df[col].max(),
                    'q25': df[col].quantile(0.25),
                    'q75': df[col].quantile(0.75)
                }
        
        # Category distribution
        if 'accessibility_category' in df.columns:
            stats['category_distribution'] = df['accessibility_category'].value_counts().to_dict()
        
        return stats