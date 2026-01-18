"""
Flask Backend Application for AI-Based File Search System
This application provides a web interface for searching files using AI algorithms.
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for
import os
import json
from datetime import datetime
from bfs import bfs_search
from dfs import dfs_search
from best_first import best_first_search
from astar import astar_search

app = Flask(__name__)

# File to store search history
SEARCH_LOG_FILE = 'search_logs.txt'


def log_search(algorithm, root_dir, target_file, file_type, result):
    """
    Log search operation to file.
    
    Args:
        algorithm (str): Algorithm name used
        root_dir (str): Root directory searched
        target_file (str): Target file name
        file_type (str): File type filter
        result (dict): Search result
    """
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_entry = {
        'timestamp': timestamp,
        'algorithm': algorithm,
        'root_dir': root_dir,
        'target_file': target_file,
        'file_type': file_type or 'All',
        'found': result.get('found', False),
        'path': result.get('path', 'N/A'),
        'nodes_visited': result.get('nodes_visited', 0),
        'execution_time': result.get('execution_time', 0)
    }
    
    try:
        with open(SEARCH_LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(json.dumps(log_entry) + '\n')
    except Exception as e:
        print(f"Error logging search: {e}")


def get_search_history():
    """
    Retrieve search history from log file.
    
    Returns:
        list: List of search log entries
    """
    history = []
    if not os.path.exists(SEARCH_LOG_FILE):
        return history
    
    try:
        with open(SEARCH_LOG_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        entry = json.loads(line)
                        history.append(entry)
                    except json.JSONDecodeError:
                        continue
        # Return in reverse chronological order (newest first)
        return history[::-1]
    except Exception as e:
        print(f"Error reading search history: {e}")
        return []


@app.route('/')
def index():
    """Home page route."""
    return render_template('index.html')


@app.route('/search', methods=['POST'])
def search():
    """
    File search route.
    Handles search requests and returns results.
    """
    try:
        # Get form data
        root_dir = request.form.get('root_dir', '').strip()
        target_file = request.form.get('target_file', '').strip()
        file_type = request.form.get('file_type', '').strip()
        algorithms = request.form.getlist('algorithms')  # Can select multiple
        
        # Validate inputs
        errors = []
        
        if not root_dir:
            errors.append('Root directory path is required')
        elif not os.path.exists(root_dir):
            errors.append(f'Root directory does not exist: {root_dir}')
        elif not os.path.isdir(root_dir):
            errors.append(f'Path is not a directory: {root_dir}')
        
        if not target_file:
            errors.append('Target file name is required')
        
        if not algorithms:
            errors.append('At least one algorithm must be selected')
        
        if errors:
            return render_template('index.html', errors=errors,
                                 root_dir=root_dir, target_file=target_file,
                                 file_type=file_type)
        
        # Perform search with selected algorithms
        results = {}
        
        if 'BFS' in algorithms:
            try:
                result = bfs_search(root_dir, target_file, file_type if file_type else None)
                results['BFS'] = result
                log_search('BFS', root_dir, target_file, file_type, result)
            except Exception as e:
                results['BFS'] = {'error': str(e), 'found': False}
        
        if 'DFS' in algorithms:
            try:
                result = dfs_search(root_dir, target_file, file_type if file_type else None)
                results['DFS'] = result
                log_search('DFS', root_dir, target_file, file_type, result)
            except Exception as e:
                results['DFS'] = {'error': str(e), 'found': False}
        
        if 'Best First' in algorithms:
            try:
                result = best_first_search(root_dir, target_file, file_type if file_type else None)
                results['Best First'] = result
                log_search('Best First', root_dir, target_file, file_type, result)
            except Exception as e:
                results['Best First'] = {'error': str(e), 'found': False}
        
        if 'A*' in algorithms:
            try:
                result = astar_search(root_dir, target_file, file_type if file_type else None)
                results['A*'] = result
                log_search('A*', root_dir, target_file, file_type, result)
            except Exception as e:
                results['A*'] = {'error': str(e), 'found': False}
        
        # Render result page
        return render_template('result.html', results=results,
                             root_dir=root_dir, target_file=target_file,
                             file_type=file_type or 'All', algorithms=algorithms)
    
    except Exception as e:
        return render_template('index.html', errors=[f'An error occurred: {str(e)}'])


@app.route('/history')
def history():
    """Search history route."""
    history_data = get_search_history()
    
    # Calculate statistics (only if history exists)
    if history_data:
        total_searches = len(history_data)
        successful_searches = sum(1 for entry in history_data if entry.get('found', False))
        failed_searches = total_searches - successful_searches
        algorithms_used = len(set(entry.get('algorithm', '') for entry in history_data if entry.get('algorithm')))
        
        stats = {
            'total': total_searches,
            'successful': successful_searches,
            'failed': failed_searches,
            'algorithms': algorithms_used
        }
    else:
        stats = None
    
    return render_template('history.html', history=history_data, stats=stats)


@app.route('/api/history')
def api_history():
    """API endpoint for search history (JSON)."""
    history_data = get_search_history()
    return jsonify(history_data)

@app.route('/reset-history', methods=['POST'])
def reset_history():
    """Clear all search history."""
    try:
        # Clear the log file
        open(SEARCH_LOG_FILE, 'w').close()
        return redirect(url_for('history'))
    except Exception as e:
        print(f"Error resetting history: {e}")
        return redirect(url_for('history'))

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return render_template('index.html', errors=['Page not found']), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return render_template('index.html', errors=['Internal server error']), 500


if __name__ == '__main__':
    # Create search logs file if it doesn't exist
    if not os.path.exists(SEARCH_LOG_FILE):
        open(SEARCH_LOG_FILE, 'w').close()
    
    # Run Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)

