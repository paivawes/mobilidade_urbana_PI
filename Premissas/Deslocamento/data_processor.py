"""
Data Processor for Urban Displacement Accessibility Index (UDAI)
Handles loading and integration of all datasets for São Paulo municipalities.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DataProcessor:
    """
    Handles data loading, cleaning, and integration for UDAI calculation.
    """
    
    def __init__(self):
        self.municipality_data = None
        self.station_data = None
        self.municipality_list = None
        self.integrated_data = None
        
    def load_municipality_data(self, file_path: str) -> pd.DataFrame:
        """
        Load municipality-level rail accessibility data from Carlos.xlsx
        
        Args:
            file_path: Path to Carlos.xlsx file
            
        Returns:
            DataFrame with municipality accessibility data
        """
        try:
            logger.info(f"Loading municipality data from {file_path}")
            df = pd.read_excel(file_path)
            
            # Clean column names
            df.columns = df.columns.str.strip()
            df = df.rename(columns={
                'Municipios': 'municipality',
                'Trens Adapatados - Índice': 'train_accessibility_index',
                'Metro Adaptados - Indíce': 'metro_accessibility_index'
            })
            
            # Clean municipality names (remove leading/trailing spaces)
            df['municipality'] = df['municipality'].str.strip()
            
            # Convert indices to numeric, handling any non-numeric values
            df['train_accessibility_index'] = pd.to_numeric(df['train_accessibility_index'], errors='coerce').fillna(0)
            df['metro_accessibility_index'] = pd.to_numeric(df['metro_accessibility_index'], errors='coerce').fillna(0)
            
            logger.info(f"Loaded data for {len(df)} municipalities")
            self.municipality_data = df
            return df
            
        except Exception as e:
            logger.error(f"Error loading municipality data: {e}")
            raise
    
    def load_station_data(self, file_path: str) -> pd.DataFrame:
        """
        Load station-level accessibility data from Estacao de trem e metro.xlsx
        
        Args:
            file_path: Path to station data file
            
        Returns:
            DataFrame with station accessibility data
        """
        try:
            logger.info(f"Loading station data from {file_path}")
            df = pd.read_excel(file_path, sheet_name='estacoes de trem e metro')
            
            # Clean column names
            df.columns = df.columns.str.strip()
            df = df.rename(columns={
                'Linhas': 'line',
                'Estações': 'station',
                'Acessibilidades': 'accessibility_features',
                'Indice': 'accessibility_index'
            })
            
            # Clean station names and extract accessibility features
            df['station'] = df['station'].str.strip()
            df['line'] = df['line'].str.strip()
            df['accessibility_features'] = df['accessibility_features'].str.strip()
            
            # Convert index to numeric
            df['accessibility_index'] = pd.to_numeric(df['accessibility_index'], errors='coerce').fillna(0)
            
            # Parse accessibility features into binary columns
            df['has_elevator'] = df['accessibility_features'].str.contains('Elevadores', case=False, na=False).astype(int)
            df['has_tactile_flooring'] = df['accessibility_features'].str.contains('piso tátil', case=False, na=False).astype(int)
            df['has_adapted_restroom'] = df['accessibility_features'].str.contains('sanitário adaptado', case=False, na=False).astype(int)
            
            # Count total accessibility features
            df['total_features'] = df['has_elevator'] + df['has_tactile_flooring'] + df['has_adapted_restroom']
            
            logger.info(f"Loaded data for {len(df)} stations")
            self.station_data = df
            return df
            
        except Exception as e:
            logger.error(f"Error loading station data: {e}")
            raise
    
    def load_municipality_list(self, file_path: str) -> pd.DataFrame:
        """
        Load complete list of São Paulo municipalities
        
        Args:
            file_path: Path to municipality list file
            
        Returns:
            DataFrame with complete municipality list
        """
        try:
            logger.info(f"Loading municipality list from {file_path}")
            df = pd.read_excel(file_path)
            
            # Clean column names and municipality names
            df.columns = df.columns.str.strip()
            df = df.rename(columns={df.columns[0]: 'municipality'})
            df['municipality'] = df['municipality'].str.strip()
            
            # Add municipality ID for reference
            df['municipality_id'] = range(1, len(df) + 1)
            
            logger.info(f"Loaded complete list of {len(df)} municipalities")
            self.municipality_list = df
            return df
            
        except Exception as e:
            logger.error(f"Error loading municipality list: {e}")
            raise
    
    def integrate_datasets(self) -> pd.DataFrame:
        """
        Integrate all datasets into a unified structure
        
        Returns:
            Integrated DataFrame with all municipalities and their data
        """
        try:
            logger.info("Integrating datasets...")
            
            # Start with complete municipality list
            integrated = self.municipality_list.copy()
            
            # Merge with municipality accessibility data
            if self.municipality_data is not None:
                integrated = integrated.merge(
                    self.municipality_data,
                    on='municipality',
                    how='left'
                )
            else:
                integrated['train_accessibility_index'] = 0
                integrated['metro_accessibility_index'] = 0
            
            # Fill missing values with 0 (no accessibility data)
            integrated['train_accessibility_index'] = integrated['train_accessibility_index'].fillna(0)
            integrated['metro_accessibility_index'] = integrated['metro_accessibility_index'].fillna(0)
            
            # Add station-level data aggregation
            if self.station_data is not None:
                # Count stations by line and municipality (approximation based on station names)
                station_summary = self._aggregate_station_data_by_municipality()
                integrated = integrated.merge(
                    station_summary,
                    on='municipality',
                    how='left'
                )
            else:
                # Add default station columns if no station data
                integrated['total_stations'] = 0
                integrated['stations_with_full_accessibility'] = 0
                integrated['stations_with_partial_accessibility'] = 0
                integrated['average_station_score'] = 0
            
            # Fill missing station data with 0
            station_cols = ['total_stations', 'stations_with_full_accessibility', 
                          'stations_with_partial_accessibility', 'average_station_score']
            for col in station_cols:
                if col in integrated.columns:
                    integrated[col] = integrated[col].fillna(0)
                else:
                    integrated[col] = 0
            
            # Add derived columns
            integrated['has_rail_transport'] = ((integrated['train_accessibility_index'] > 0) | 
                                              (integrated['metro_accessibility_index'] > 0)).astype(int)
            integrated['total_rail_accessibility'] = (integrated['train_accessibility_index'] + 
                                                    integrated['metro_accessibility_index'])
            
            # Add demographic and geographic factors (placeholder values for now)
            integrated = self._add_demographic_geographic_factors(integrated)
            
            logger.info(f"Successfully integrated datasets for {len(integrated)} municipalities")
            self.integrated_data = integrated
            return integrated
            
        except Exception as e:
            logger.error(f"Error integrating datasets: {e}")
            raise
    
    def _aggregate_station_data_by_municipality(self) -> pd.DataFrame:
        """
        Aggregate station data by municipality (approximation based on station names)
        
        Returns:
            DataFrame with station summary by municipality
        """
        # Create a mapping of stations to municipalities based on common patterns
        station_municipality_map = self._create_station_municipality_mapping()
        
        # Add municipality to station data
        station_data_with_mun = self.station_data.copy()
        station_data_with_mun['municipality'] = station_data_with_mun['station'].map(station_municipality_map)
        
        # Aggregate by municipality
        station_summary = station_data_with_mun.groupby('municipality').agg({
            'station': 'count',
            'accessibility_index': ['sum', 'mean'],
            'total_features': ['sum', 'mean']
        }).reset_index()
        
        # Flatten column names
        station_summary.columns = ['municipality', 'total_stations', 
                                 'stations_with_full_accessibility', 'average_station_score',
                                 'total_features', 'avg_features_per_station']
        
        # Calculate stations with partial accessibility (index = 0 but has features)
        station_summary['stations_with_partial_accessibility'] = (
            station_summary['total_stations'] - station_summary['stations_with_full_accessibility']
        )
        
        return station_summary
    
    def _create_station_municipality_mapping(self) -> Dict[str, str]:
        """
        Create mapping from station names to municipalities based on common patterns
        
        Returns:
            Dictionary mapping station names to municipalities
        """
        mapping = {}
        
        # São Paulo stations (most common)
        sao_paulo_stations = [
            'Tucuruvi', 'Parada Inglesa', 'Jardim São Paulo - Ayrton Senna', 'Santana', 'Carandiru',
            'Portuguesa-Tietê', 'Armênia', 'Tiradentes', 'Luz', 'São Bento', 'Sé', 'Japão-Liberdade',
            'São Joaquim', 'Vergueiro', 'Paraíso', 'Ana Rosa', 'Vila Mariana', 'Santa Cruz',
            'Praça da Árvore', 'Saúde', 'São Judas', 'Conceição', 'Jabaquara', 'Vila Madalena',
            'Sumaré', 'Clínicas', 'Consolação', 'Trianon-MASP', 'Brigadeiro', 'Chácara Klabin',
            'Santos-Imigrantes', 'Alto do Ipiranga', 'Sacomã', 'Tamanduateí', 'Vila Prudente',
            'Palmeiras-Barra Funda', 'Marechal Deodoro', 'Santa Cecília', 'República', 'Anhangabaú',
            'Pedro II', 'Brás', 'Bresser-Mooca', 'Belém', 'Tatuapé', 'Carrão', 'Penha',
            'Vila Matilde', 'Guilhermina-Esperança', 'Patriarca-Vila Ré', 'Artur Alvim',
            'Corinthians-Itaquera', 'Higienópolis-Mackenzie', 'Paulista', 'Oscar Freire',
            'Fradique Coutinho', 'Faria Lima', 'Pinheiros', 'Butantã', 'São Paulo-Morumbi',
            'Vila Sônia', 'Capão Redondo', 'Campo Limpo', 'Vila das Belezas', 'Giovanni Gronchi',
            'Santo Amaro', 'Largo Treze', 'Adolfo Pinheiro', 'Alto da Boa Vista', 'Borba Gato',
            'Brooklin', 'Campo Belo', 'Eucaliptos', 'Moema', 'AACD-Servidor', 'Hospital São Paulo',
            'Hebraica-Rebouças', 'Cidade Jardim', 'Vila Olímpia', 'Berrini', 'Morumbi',
            'Granja Julieta', 'João Dias', 'Socorro', 'Jurubatuba', 'Autódromo', 'Primavera-Interlagos',
            'Grajaú', 'Mendes - Vila Natal', 'Varginha', 'Vila Prudente', 'Oratório', 'São Lucas',
            'Camilo Haddad', 'Vila Tolstói', 'Vila União', 'Jardim Planalto', 'Sapopemba',
            'Fazenda da Juta', 'São Mateus', 'Jardim Colonial'
        ]
        
        for station in sao_paulo_stations:
            mapping[station] = 'São Paulo'
        
        # Other municipality mappings based on station names
        other_mappings = {
            'Júlio Prestes': 'São Paulo',
            'Água Branca': 'São Paulo',
            'Lapa': 'São Paulo',
            'Domingos de Moraes': 'São Paulo',
            'Imperatriz Leopoldina': 'São Paulo',
            'Presidente Altino': 'Osasco',
            'Osasco': 'Osasco',
            'Comandante Sampaio': 'Osasco',
            'Quitaúna': 'Osasco',
            'General Miguel Costa': 'Osasco',
            'Carapicuíba': 'Carapicuíba',
            'Santa Terezinha': 'Carapicuíba',
            'Antônio João': 'Carapicuíba',
            'Barueri': 'Barueri',
            'Jardim Belval': 'Barueri',
            'Jardim Silveira': 'Barueri',
            'Jandira': 'Jandira',
            'Sagrado Coração': 'Jandira',
            'Engenheiro Cardoso': 'Jandira',
            'Itapevi': 'Itapevi',
            'Santa Rita': 'Itapevi',
            'Ambuitá': 'Itapevi',
            'Amador Bueno': 'Itapevi',
            'Ceasa': 'Osasco',
            'Villa Lobos-Jaguaré': 'São Paulo',
            'Cidade Universitária': 'São Paulo',
            'Juventus-Mooca': 'São Paulo',
            'Ipiranga': 'São Paulo',
            'São Caetano do Sul': 'São Caetano do Sul',
            'Utinga': 'São Caetano do Sul',
            'Prefeito Saladino': 'São Caetano do Sul',
            'Santo André': 'Santo André',
            'Capuava': 'Santo André',
            'Mauá': 'Mauá',
            'Guapituba': 'Mauá',
            'Ribeirão Pires': 'Ribeirão Pires',
            'Rio Grande da Serra': 'Rio Grande da Serra',
            'Dom Bosco': 'São Paulo',
            'José Bonifácio': 'São Paulo',
            'Guaianases': 'São Paulo',
            'Antônio Gianetti Neto': 'São Paulo',
            'Ferraz de Vasconcelos': 'Ferraz de Vasconcelos',
            'Poá': 'Poá',
            'Calmon Viana': 'Poá',
            'Suzano': 'Suzano',
            'Jundiapeba': 'Mogi das Cruzes',
            'Brás Cubas': 'Mogi das Cruzes',
            'Mogi das Cruzes': 'Mogi das Cruzes',
            'Estudantes': 'Mogi das Cruzes',
            'Engenheiro Goulart': 'São Paulo',
            'USP Leste': 'São Paulo',
            'Comendador Ermelino': 'São Paulo',
            'São Miguel Paulista': 'São Paulo',
            'Jardim Helena-Vila Maria': 'São Paulo',
            'Itaim Paulista': 'São Paulo',
            'Jardim Romano': 'São Paulo',
            'Engenheiro Manoel Feio': 'Itaquaquecetuba',
            'Itaquaquecetuba': 'Itaquaquecetuba',
            'Aracaré': 'Itaquaquecetuba',
            'Guarulhos-Cecap': 'Guarulhos',
            'Aeroporto-Guarulhos': 'Guarulhos',
            'Piqueri': 'São Paulo',
            'Pirituba': 'São Paulo',
            'Vila Clarice': 'São Paulo',
            'Jaraguá': 'São Paulo',
            'Vila Aurora': 'São Paulo',
            'Perus': 'São Paulo',
            'Caieiras': 'Caieiras',
            'Franco da Rocha': 'Franco da Rocha',
            'Baltazar Fidélis': 'Franco da Rocha',
            'Franco Morato': 'Franco Morato',
            'Botujuru': 'Franco Morato',
            'Campo Limpo Paulista': 'Campo Limpo Paulista',
            'Várzea Paulista': 'Várzea Paulista',
            'Jundiaí': 'Jundiaí'
        }
        
        mapping.update(other_mappings)
        return mapping
    
    def _add_demographic_geographic_factors(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Add demographic and geographic adjustment factors
        
        Args:
            df: DataFrame with municipality data
            
        Returns:
            DataFrame with added demographic and geographic factors
        """
        # Metropolitan area classification (simplified)
        metropolitan_municipalities = [
            'São Paulo', 'Guarulhos', 'Campinas', 'São Bernardo do Campo', 'Santo André',
            'Osasco', 'São José dos Campos', 'Ribeirão Preto', 'Sorocaba', 'Mauá',
            'São José do Rio Preto', 'Mogi das Cruzes', 'Santos', 'Diadema', 'Jundiaí',
            'Carapicuíba', 'Piracicaba', 'Bauru', 'São Vicente', 'Itaquaquecetuba',
            'Franco da Rocha', 'Guarujá', 'Taubaté', 'Limeira', 'Suzano', 'Taboão da Serra',
            'Sumaré', 'Barueri', 'Embu das Artes', 'Indaiatuba', 'Cotia', 'Americana',
            'Marília', 'Ferraz de Vasconcelos', 'Francisco Morato', 'Itapecerica da Serra',
            'Itapevi', 'Poá', 'Várzea Paulista', 'Atibaia', 'Jundiaí', 'São Caetano do Sul',
            'Campo Limpo Paulista', 'Mogi Guaçu', 'Itapetininga', 'Cubatão', 'Avaré',
            'Hortolândia', 'Rio Claro', 'Votorantim', 'São Carlos', 'Araraquara',
            'Jacareí', 'São José dos Campos', 'Pindamonhangaba', 'Bragança Paulista',
            'Itapira', 'Cosmópolis', 'Araçatuba', 'Presidente Prudente', 'Marília',
            'Botucatu', 'Franca', 'São João da Boa Vista', 'Lorena', 'Tupã', 'Sertãozinho',
            'Birigui', 'Lins', 'Jaboticabal', 'Bebedouro', 'Piracicaba', 'Limeira',
            'Rio Claro', 'Americana', 'Santa Bárbara d\'Oeste', 'Sumaré', 'Hortolândia',
            'Nova Odessa', 'Valinhos', 'Vinhedo', 'Itatiba', 'Morungaba', 'Jaguariúna',
            'Pedreira', 'Cosmópolis', 'Artur Nogueira', 'Engenheiro Coelho', 'Santa Gertrudes',
            'Cordeirópolis', 'Charqueada', 'Piracicaba', 'Limeira', 'Rio Claro'
        ]
        
        # Add metropolitan area indicator
        df['is_metropolitan'] = df['municipality'].isin(metropolitan_municipalities).astype(int)
        
        # Population density categories (simplified - would need actual population data)
        # For now, use metropolitan status as proxy
        df['population_density_factor'] = np.where(df['is_metropolitan'] == 1, 1.2, 1.0)
        
        # Geographic factors (simplified)
        # Coastal municipalities
        coastal_municipalities = [
            'Santos', 'São Vicente', 'Guarujá', 'Praia Grande', 'Ubatuba', 'Ilhabela',
            'Caraguatatuba', 'São Sebastião', 'Bertioga', 'Mongaguá', 'Itanhaém',
            'Peruíbe', 'Ilha Comprida', 'Cananéia', 'Iguape', 'Jacupiranga', 'Pariquera-Açu'
        ]
        
        df['is_coastal'] = df['municipality'].isin(coastal_municipalities).astype(int)
        
        # Geographic adjustment factor
        df['geographic_factor'] = np.where(df['is_coastal'] == 1, 0.9, 
                                        np.where(df['is_metropolitan'] == 1, 1.1, 1.0))
        
        # Demographic adjustment factor (combination of population density and metropolitan status)
        df['demographic_adjustment'] = df['population_density_factor']
        
        return df
    
    def get_integrated_data(self) -> pd.DataFrame:
        """
        Get the integrated dataset
        
        Returns:
            Integrated DataFrame or None if not yet created
        """
        return self.integrated_data
    
    def get_data_summary(self) -> Dict:
        """
        Get summary statistics of the integrated data
        
        Returns:
            Dictionary with summary statistics
        """
        if self.integrated_data is None:
            return {}
        
        summary = {
            'total_municipalities': len(self.integrated_data),
            'municipalities_with_rail': self.integrated_data['has_rail_transport'].sum(),
            'municipalities_with_train': (self.integrated_data['train_accessibility_index'] > 0).sum(),
            'municipalities_with_metro': (self.integrated_data['metro_accessibility_index'] > 0).sum(),
            'metropolitan_municipalities': self.integrated_data['is_metropolitan'].sum(),
            'coastal_municipalities': self.integrated_data['is_coastal'].sum(),
            'total_stations': self.integrated_data['total_stations'].sum(),
            'stations_with_full_accessibility': self.integrated_data['stations_with_full_accessibility'].sum(),
            'stations_with_partial_accessibility': self.integrated_data['stations_with_partial_accessibility'].sum()
        }
        
        return summary