from abc import ABC, abstractmethod

class BaseAnalyzer(ABC):
    
    @abstractmethod
    def load_data(self, source):
        """Load data from the specified source."""
        pass

    @abstractmethod
    def analyze(self):
        """Perform data analysis and return results."""
        pass

    @abstractmethod
    def visualize_results(self):
        """Visualize the analysis results."""
        pass

    def save_results(self, results, destination):
        """Save the analysis results to the specified destination."""
        # Implementation of saving results (could be to a file, database, etc.)
        pass
