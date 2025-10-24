import requests
import json
import csv
import sys

# Your GitHub username
USERNAME = "AmirhosseinDotZip"

def fetch_all_starred_repos(username):
    """
    Fetches all starred repositories for a given GitHub user using the API.
    Handles pagination to get all results.
    """
    print(f"Starting to fetch starred repos for {username}...")
    
    # This is the base API endpoint
    base_url = f"https://api.github.com/users/{username}/starred"
    
    # We set per_page=100 (the max) to reduce the number of API calls
    params = {'per_page': 100, 'page': 1}
    
    all_repos = []
    
    while True:
        try:
            # Make the API request
            response = requests.get(base_url, params=params)
            
            # Raise an error if the request was unsuccessful
            response.raise_for_status() 
            
            data = response.json()
            
            # If the page is empty, we've reached the end
            if not data:
                break
                
            # Process the data for this page
            for repo in data:
                all_repos.append({
                    'repo_name': repo['full_name'],
                    'stars': repo['stargazers_count']
                })
            
            print(f"  ...fetched page {params['page']} ({len(data)} repos)")
            
            # Go to the next page
            params['page'] += 1
            
        except requests.exceptions.HTTPError as e:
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
    # Use sorted() with a lambda function to specify the 'stars' key
    # reverse=True gives descending order
    return sorted(repos, key=lambda x: x['stars'], reverse=True)

# --- Exporter Functions ---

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
        
    # Get the headers from the keys of the first item
    headers = data[0].keys()
    
    with open(filename, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()  # Write the column titles
        writer.writerows(data) # Write all the data
    print(f"Successfully exported data to {filename}")

def export_to_txt(data, filename):
    """Saves the data to a simple TXT file."""
    with open(filename, 'w', encoding='utf-8') as f:
        for item in data:
            f.write(f"{item['repo_name']}, Stars: {item['stars']}\n")
    print(f"Successfully exported data to {filename}")

# --- Main script execution ---

if __name__ == "__main__":
    # Step 1: Fetch all data from the API
    repos_list = fetch_all_starred_repos(USERNAME)
    
    if repos_list:
        # Step 2: Sort the data
        sorted_list = sort_repos(repos_list)
        
        # You can see a preview
        print("\n--- Top 5 Starred Repos ---")
        for repo in sorted_list[:5]:
            print(f"{repo['repo_name']} (Stars: {repo['stars']})")
        
        # Step 3: Export to all formats
        print("\n--- Exporting Files ---")
        export_to_json(sorted_list, "github_stars.json")
        export_to_csv(sorted_list, "github_stars.csv")
        export_to_txt(sorted_list, "github_stars.txt")