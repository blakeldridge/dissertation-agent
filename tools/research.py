from typing import List, Dict

from schemas.paper import PaperMetadata

def search_term_generator(query:str, limit:int=5) -> List[str]:
    """
    Create list of search terms from a query

    Args:
        query (str): Search query
        limit (int): Maximum numbers of search terms to return

    Returns:
        list[str] : List of search terms
    """

    print("Generating Search Terms...")
    return []

def search_papers(search_term:str, limit:int=5) -> PaperMetadata:
    """
    Search for academic papers on arXiv matching search term

    Each returned paper dictionary must contain:
        - title (str)
        - abstract (str)
        - pdf_url (str)

    Args:
        search_term (str): Search term to find
        limit (int): Maximum number of papers to return
    
    Returns:
        PaperMetadata: Paper's metadata
    """
    print(f"Searching for Papers related to '{search_term}'...")
    return []

def filter_papers(papers:List[PaperMetadata], num_papers:int) -> List[PaperMetadata]:
    """
    Identifies papers with the most promise

    Args:
        papers (list[dict]): List of paper metadatas
        num_papers (int): desired number of papers

    Returns:
        List[dict]: Most relevant papers
    """
    print("Filtering papers...")
    return []