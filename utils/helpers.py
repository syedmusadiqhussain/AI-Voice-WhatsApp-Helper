"""
Helper Utilities
==============
General purpose utility functions for the application.
"""

import os

def cleanup_file(file_path: str):
    """
    Safely delete a file from the filesystem.
    
    Args:
        file_path (str): The absolute or relative path to the file to delete.
        
    Note:
        Silently ignores errors if file doesn't exist or cannot be deleted.
    """
    try:
        if os.path.exists(file_path):
            os.unlink(file_path)
    except Exception as e:
        # Just print or log error if needed, but here we keep it simple
        pass
