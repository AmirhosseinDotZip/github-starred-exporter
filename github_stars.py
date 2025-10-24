import requests
import json
import csv
import sys
import argparse  # New import
import os        # New import

def fetch_all_starred_repos(username):
    """
    Fetches all starred repositories for a given GitHub user using the API.
    Handles pagination to get all results.
    """
    print(f"Starting to fetch starred repos for {username}...")
    
    base_url = f"https://api.github.com/users/{username}/starred"
    params = {'per_page': 100, 'page': 1}
    all_repos = []
    
    while True:
        try:
            response = requests.get(base_url, params=params)
            response.raise_for_status() 
            data = response.json()
            
            if not data:
                break
                
            for repo in data:
                all_repos.append({
                    'repo_name': repo['full_name'],
                    'stars': repo['stargazers_count']
                })
            
            print(f"  ...fetched page {params['page']} ({len(data)} repos)")
            params['page'] += 1
            
        except requests.exceptions.HTTPError as e:
            # Handle user not found specifically
            if response.status_code == 404:
                print(f"Error: User '{username}' not found.")
                return None # Return None to stop the script
            print(f"HTTP Error: {e}")
            print(f"Body: {response.text}")
            break
        except requests.exceptions.RequestException as e:
            print(f"An error occurred: {e}")
            break
            
    print(f"Finished fetching. Found {len(all_repos)} total starred repos.\n")
    return all_repos

def sort_repos(repos):
    """
    Sorts the list of repos by star count in descending order.
    """
    print("Sorting repos by star count...")
    return sorted(repos, key=lambda x: x['stars'], reverse=True)

# --- Exporter Functions (No changes needed) ---

def export_to_json(data, filename):
    """Saves the data to a JSON file."""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
    print(f"Successfully exported data to {filename}")

def export_to_csv(data, filename):
    """Saves the data to a CSV file."""
    if not data:
        print("No data to export.")
        return
        
    headers = data[0].keys()
    
    with open(filename, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)
    print(f"Successfully exported data to {filename}")

def export_to_txt(data, filename):
    """Saves the data to a simple TXT file."""
    with open(filename, 'w', encoding='utf-8') as f:
        for item in data:
            f.write(f"{item['repo_name']}, Stars: {item['stars']}\n")
    print(f"Successfully exported data to {filename}")

# --- Main script execution (Updated) ---

if __name__ == "__main__":
    # 1. Set up the argument parser
    parser = argparse.ArgumentParser(description="Fetch and export a GitHub user's starred repos.")
    
    parser.add_argument(
        "--user", 
        type=str, 
        required=True, 
        help="The GitHub username to fetch."
    )
    
    parser.add_argument(
        "--formats",
        nargs='+',  # This allows one or more arguments (e.g., csv json)
        required=True,
        choices=['csv', 'json', 'txt'], # Validates input
        help="The file format(s) to export (e.g., csv json txt)."
    )
    
    # 2. Parse the arguments from the command line
    args = parser.parse_args()
    
    username = args.user
    formats = args.formats
    
    # 3. Create the output directory based on the username
    output_dir = username
    os.makedirs(output_dir, exist_ok=True) # exist_ok=True prevents errors if it already exists
    print(f"Output will be saved in: ./{output_dir}/\n")
    
    # 4. Fetch and sort the data
    repos_list = fetch_all_starred_repos(username)
    
    # 5. Proceed only if data was successfully fetched
    if repos_list:
        sorted_list = sort_repos(repos_list)
        
        print("\n--- Top 5 Starred Repos ---")
        for repo in sorted_list[:5]:
            print(f"{repo['repo_name']} (Stars: {repo['stars']})")
        
        # 6. Conditionally export based on the --formats argument
        print("\n--- Exporting Files ---")
        
        if 'json' in formats:
            # Use os.path.join to correctly create the file path
            filepath = os.path.join(output_dir, "github_stars.json")
            export_to_json(sorted_list, filepath)
            
        if 'csv' in formats:
            filepath = os.path.join(output_dir, "github_stars.csv")
            export_to_csv(sorted_list, filepath)
            
        if 'txt' in formats:
            filepath = os.path.join(output_dir, "github_stars.txt")
            export_to_txt(sorted_list, filepath)
            
        print("\nAll tasks complete.")