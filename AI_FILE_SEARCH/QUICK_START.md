# Quick Start Guide

## Installation

1. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   python app.py
   ```

3. **Access the Application**:
   Open your web browser and go to: `http://localhost:5000`

## Example Usage

1. **Basic Search**:
   - Root Directory: `C:\Users\YourName\Documents`
   - Target File: `example.txt`
   - Select Algorithm: BFS
   - Click "Start Search"

2. **Compare Multiple Algorithms**:
   - Select multiple algorithms (e.g., BFS, DFS, A*)
   - Compare execution times and nodes visited

3. **Filter by File Type**:
   - Enter file type: `txt` or `pdf`
   - Only files with that extension will be searched

## Testing

1. **Test with a small directory first** to verify functionality
2. **Try different algorithms** on the same search to see performance differences
3. **Check the History page** to view all previous searches
4. **Test error handling** by entering invalid paths

## Troubleshooting

- **Port 5000 already in use**: Change port in `app.py` (line ~214)
- **Permission errors**: Ensure you have read access to the directory
- **Module not found**: Make sure all Python files are in the same directory
- **Invalid path**: Use absolute paths, e.g., `C:\Users\...` on Windows

## Project Files

- `app.py` - Main Flask application
- `bfs.py`, `dfs.py`, `best_first.py`, `astar.py` - AI algorithms
- `templates/` - HTML templates
- `static/style.css` - Styling
- `search_logs.txt` - Search history log
- `requirements.txt` - Dependencies

