"""
Best First Search Algorithm for File System Traversal
Best First Search uses a heuristic to prioritize which nodes to explore first.
Heuristic: Shorter paths (fewer directory levels) are prioritized.
"""

import os
import time
import heapq


def calculate_heuristic(current_path, target_file):
    """
    Calculate heuristic value for Best First Search.
    Lower value = higher priority (closer to root, more likely to find file).
    
    Args:
        current_path (str): Current path being evaluated
        target_file (str): Target file name
    
    Returns:
        int: Heuristic value (number of directory levels from root)
    """
    # Heuristic: number of path separators (directory depth)
    # Also add penalty if filename doesn't match partially
    depth = current_path.count(os.sep)
    
    # Bonus if filename matches partially
    path_basename = os.path.basename(current_path).lower()
    target_lower = target_file.lower()
    
    if target_lower in path_basename or path_basename in target_lower:
        depth -= 10  # Priority boost for partial matches
    
    return depth


def best_first_search(root_dir, target_file, file_type_filter=None):
    """
    Perform Best First Search to find a file in the directory structure.
    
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
    # Priority queue: (heuristic_value, counter, path)
    priority_queue = []
    heapq.heappush(priority_queue, (0, 0, root_dir))
    visited = set()
    counter = 0
    
    # Normalize target file name for case-insensitive search
    target_lower = target_file.lower()
    
    # Normalize file type filter
    if file_type_filter and not file_type_filter.startswith('.'):
        file_type_filter = '.' + file_type_filter.lower()
    elif file_type_filter:
        file_type_filter = file_type_filter.lower()
    
    while priority_queue:
        _, _, current_path = heapq.heappop(priority_queue)
        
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
            
            # If directory, add all children to priority queue
            elif os.path.isdir(current_path):
                try:
                    entries = os.listdir(current_path)
                    for entry in entries:
                        full_path = os.path.join(current_path, entry)
                        if full_path not in visited:
                            heuristic = calculate_heuristic(full_path, target_file)
                            counter += 1
                            heapq.heappush(priority_queue, (heuristic, counter, full_path))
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

