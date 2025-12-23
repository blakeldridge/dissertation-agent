from schemas.paper import PaperContent

def read_paper(link : str) -> PaperContent:
    """
    Reads pdf file and extracts key data

    Args:
        link (str): PDF file link

    Returns:
        PaperContent: Papers key sections and insights
    """
    print(f"Reading paper at '{link}'...")
    return {}
