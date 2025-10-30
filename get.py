#!/usr/bin/env python3
"""
FAIRify YAML Retriever
Retrieves YAML card files from the FAIRify file server and stores them in objects.
"""

import requests
import yaml
import json
from typing import Dict, List, Optional
from pathlib import Path
import logging

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class FAIRifyRetriever:
    """
    A class to retrieve and manage YAML cards from the FAIRify file server.
    """
    
    def __init__(self, base_url: str = "http://149.165.155.66/fairify/"):
        """
        Initialize the FAIRify retriever.
        
        Args:
            base_url: Base URL of the FAIRify file server
        """
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'FAIRify-Python-Client/1.0'
        })
        
    def get_available_files(self) -> List[str]:
        """
        Get list of available YAML files from the server.
        
        Returns:
            List of available YAML filenames
        """
        try:
            response = self.session.get(self.base_url)
            response.raise_for_status()
            
            # Parse the directory listing (basic HTML parsing)
            files = []
            for line in response.text.split('\n'):
                if '.yaml' in line and 'href=' in line:
                    # Extract filename from HTML
                    start = line.find('href="') + 6
                    end = line.find('"', start)
                    if start > 5 and end > start:
                        filename = line[start:end]
                        files.append(filename)
            
            logger.info(f"Found {len(files)} YAML files available")
            return files
            
        except requests.RequestException as e:
            logger.error(f"Error retrieving file list: {e}")
            return []
    
    def retrieve_yaml(self, filename: str) -> Optional[Dict]:
        """
        Retrieve a specific YAML file from the server.
        
        Args:
            filename: Name of the YAML file to retrieve
            
        Returns:
            Parsed YAML content as a dictionary, or None if failed
        """
        url = f"{self.base_url}/{filename}"
        
        try:
            logger.info(f"Retrieving {filename} from {url}")
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            # Parse YAML content
            yaml_content = yaml.safe_load(response.text)
            logger.info(f"Successfully retrieved and parsed {filename}")
            return yaml_content
            
        except requests.RequestException as e:
            logger.error(f"Error retrieving {filename}: {e}")
            return None
        except yaml.YAMLError as e:
            logger.error(f"Error parsing YAML for {filename}: {e}")
            return None
    
    def retrieve_all_yamls(self) -> Dict[str, Dict]:
        """
        Retrieve all available YAML files.
        
        Returns:
            Dictionary mapping filenames to their parsed content
        """
        files = self.get_available_files()
        all_data = {}
        
        for filename in files:
            data = self.retrieve_yaml(filename)
            if data:
                all_data[filename] = data
            else:
                logger.warning(f"Failed to retrieve {filename}")
        
        logger.info(f"Successfully retrieved {len(all_data)} out of {len(files)} files")
        return all_data
    
    def save_to_file(self, data: Dict, filename: str, format: str = 'yaml') -> bool:
        """
        Save data to a local file.
        
        Args:
            data: Data to save
            filename: Local filename
            format: 'yaml' or 'json'
            
        Returns:
            True if successful, False otherwise
        """
        try:
            if format.lower() == 'yaml':
                with open(filename, 'w') as f:
                    yaml.dump(data, f, default_flow_style=False, indent=2)
            elif format.lower() == 'json':
                with open(filename, 'w') as f:
                    json.dump(data, f, indent=2)
            else:
                raise ValueError("Format must be 'yaml' or 'json'")
            
            logger.info(f"Data saved to {filename}")
            return True
            
        except Exception as e:
            logger.error(f"Error saving to {filename}: {e}")
            return False
    
    def get_dataset_info(self, yaml_data: Dict) -> Dict:
        """
        Extract key information from a YAML dataset card.
        
        Args:
            yaml_data: Parsed YAML data
            
        Returns:
            Dictionary with key dataset information
        """
        info = {
            'filename': 'unknown',
            'title': 'Unknown',
            'description': 'No description available',
            'size': 'Unknown',
            'format': 'Unknown',
            'license': 'Unknown'
        }
        
        # Common fields to look for in FAIR data cards
        if isinstance(yaml_data, dict):
            info.update({
                'title': yaml_data.get('name', yaml_data.get('title', 'Unknown')),
                'description': yaml_data.get('description', yaml_data.get('summary', 'No description available')),
                'size': yaml_data.get('size', yaml_data.get('dataset_size', 'Unknown')),
                'format': yaml_data.get('format', yaml_data.get('data_format', 'Unknown')),
                'license': yaml_data.get('license', yaml_data.get('licence', 'Unknown'))
            })
        
        return info


def main():
    """
    Main function to demonstrate usage.
    """
    # Initialize the retriever
    retriever = FAIRifyRetriever()
    
    print("=== FAIRify YAML Retriever ===\n")
    
    # Get list of available files
    print("1. Getting available files...")
    files = retriever.get_available_files()
    print(f"Available files: {files}\n")
    
    # Retrieve a specific file (let's try the Wikipedia one as it's likely to be interesting)
    if files:
        print("2. Retrieving Wikipedia dataset card...")
        wikipedia_data = retriever.retrieve_yaml('wikipedia.yaml')
        
        if wikipedia_data:
            print("Wikipedia dataset info:")
            info = retriever.get_dataset_info(wikipedia_data)
            for key, value in info.items():
                print(f"  {key}: {value}")
            
            # Save to local file
            retriever.save_to_file(wikipedia_data, 'wikipedia_dataset.yaml')
            print("\nWikipedia data saved to 'wikipedia_dataset.yaml'")
    
    # Retrieve all files (commented out to avoid overwhelming output)
    # print("\n3. Retrieving all files...")
    # all_data = retriever.retrieve_all_yamls()
    # print(f"Retrieved {len(all_data)} files successfully")


if __name__ == "__main__":
    main()


