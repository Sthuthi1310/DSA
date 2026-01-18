"""
A* Search Algorithm for File System Traversal
A* Search combines the actual cost (path length) with a heuristic estimate.
Cost: Number of directories traversed
Heuristic: Similarity to target filename
"""

import os
import time
import heapq


def calculate_astar_cost(current_path, root_dir):
    """
    Calculate the actual cost (path length) from root to current path.
    
    Args:
        current_path (str): Current path being evaluated
        root_dir (str): Root directory path
    
    Returns:
        int: Cost value (number of directory levels from root)
    """
    # Calculate depth from root
    rel_path = os.path.relpath(current_path, root_dir)
    if rel_path == '.':
        return 0
    return rel_path.count(os.sep) + 1


def calculate_astar_heuristic(current_path, target_file):
    """
    Calculate heuristic estimate for A* Search.
    Lower value = better estimate (more similar to target).
    
    Args:
        current_path (str): Current path being evaluated
        target_file (str): Target file name
    
    Returns:
        int: Heuristic value (penalty for dissimilarity)
    """
    path_basename = os.path.basename(current_path).lower()
    target_lower = target_file.lower()
    
    # Calculate simple string similarity (Levenshtein-like, simplified)
    if path_basename == target_lower:
        return 0  # Perfect match
    elif target_lower in path_basename or path_basename in target_lower:
        return 5  # Partial match
    else:
        # Calculate character difference
        common_chars = sum(1 for c in target_lower if c in path_basename)
        penalty = len(target_lower) - common_chars
        return penalty * 2  # Penalty for dissimilarity


def astar_search(root_dir, target_file, file_type_filter=None):
    """
    Perform A* Search to find a file in the directory structure.
    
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
    # Priority queue: (f_score, counter, path)
    # f_score = g_score (cost) + h_score (heuristic)
    priority_queue = []
    # Track g_scores (cost from root)
    g_scores = {root_dir: 0}
    
    # Calculate initial f_score
    g_score = g_scores[root_dir]
    h_score = calculate_astar_heuristic(root_dir, target_file)
    f_score = g_score + h_score
    
    heapq.heappush(priority_queue, (f_score, 0, root_dir))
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
                            # Calculate cost (g_score)
                            g_score = calculate_astar_cost(full_path, root_dir)
                            
                            # Calculate heuristic (h_score)
                            h_score = calculate_astar_heuristic(full_path, target_file)
                            
                            # Calculate f_score = g_score + h_score
                            f_score = g_score + h_score
                            
                            # Update g_score if we found a better path
                            if full_path not in g_scores or g_score < g_scores[full_path]:
                                g_scores[full_path] = g_score
                                counter += 1
                                heapq.heappush(priority_queue, (f_score, counter, full_path))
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

