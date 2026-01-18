"""
Depth First Search (DFS) Algorithm for File System Traversal
DFS explores as far as possible along each branch before backtracking.
"""

import os
import time
from collections import deque


def dfs_search(root_dir, target_file, file_type_filter=None):
    """
    Perform Depth First Search to find a file in the directory structure.
    
    Args:
        root_dir (str): Root directory to start search from
        target_file (str): Name of the file to search for
        file_type_filter (str, optional): File extension filter (e.g., '.txt', '.pdf')
    
    Returns:
        dict: Contains 'found', 'path', 'nodes_visited', 'execution_time', 'search_path'
    """
    start_time = time.time()
    nodes_visited = 0
    search_path = []
    stack = [root_dir]
    visited = set()
    
    # Normalize target file name for case-insensitive search
    target_lower = target_file.lower()
    
    # Normalize file type filter
    if file_type_filter and not file_type_filter.startswith('.'):
        file_type_filter = '.' + file_type_filter.lower()
    elif file_type_filter:
        file_type_filter = file_type_filter.lower()
    
    while stack:
        current_path = stack.pop()
        
        # Skip if already visited
        if current_path in visited:
            continue
        
        visited.add(current_path)
        nodes_visited += 1
        search_path.append(current_path)
        
        try:
            # Check if current path is a file
            if os.path.isfile(current_path):
                filename = os.path.basename(current_path)
                
                # Check file type filter
                if file_type_filter:
                    if not filename.lower().endswith(file_type_filter):
                        continue
                
                # Check if filename matches target
                if filename.lower() == target_lower:
                    execution_time = time.time() - start_time
                    return {
                        'found': True,
                        'path': current_path,
                        'nodes_visited': nodes_visited,
                        'execution_time': round(execution_time, 4),
                        'search_path': search_path
                    }
            
            # If directory, add all children to stack (in reverse order for consistent traversal)
            elif os.path.isdir(current_path):
                try:
                    entries = os.listdir(current_path)
                    # Add in reverse order so we traverse in forward order
                    for entry in reversed(entries):
                        full_path = os.path.join(current_path, entry)
                        if full_path not in visited:
                            stack.append(full_path)
                except PermissionError:
                    # Skip directories we don't have permission to access
                    continue
                except OSError:
                    # Skip invalid paths
                    continue
        
        except (OSError, PermissionError) as e:
            # Skip files/directories we can't access
            continue
    
    execution_time = time.time() - start_time
    return {
        'found': False,
        'path': None,
        'nodes_visited': nodes_visited,
        'execution_time': round(execution_time, 4),
        'search_path': search_path
    }

