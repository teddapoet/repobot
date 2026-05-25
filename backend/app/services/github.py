import base64
from github import Github
from app.core.config import settings

def get_github_client() -> Github:
    return Github(settings.github_token)

def fetch_repo_files(repo_url: str) -> list[dict]:
    """
    Takes a GitHub URL like https://github.com/owner/repo
    Returns a list of {path, content} dicts for all readable files
    """
    
    parts = repo_url.rstrip("/").split("/")
    repo_name = parts[-1]
    repo_owner = parts[-2]
    # print(f"Fetching: {repo_owner}/{repo_name}") 


    github_client = get_github_client()
    repo = github_client.get_repo(f"{repo_owner}/{repo_name}")
    # print(f"Repo found: {repo.full_name}")
    
    tree = repo.get_git_tree(sha="HEAD", recursive=True).tree
    # print(f"Tree size: {len(tree)}")

    
    files = []

    ALLOWED_EXTENSIONS = {
        # Python
        ".py",
        # JavaScript/TypeScript
        ".js", ".ts", ".jsx", ".tsx",
        # .NET
        ".cs", ".csproj", ".sln", ".razor",
        # Config/docs
        ".md", ".txt", ".yaml", ".yml", ".json",
        ".html", ".css", ".env.example",
        # Other common languages
        ".go", ".rs", ".java", ".rb", ".php",
        ".toml", ".xml",
    }

    MAX_FILES = 100

    for item in tree:
        if not any(item.path.endswith(ext) for ext in ALLOWED_EXTENSIONS):
            continue
        if len(files) >= MAX_FILES:
            break
        
        try: 
            file_content = repo.get_contents(item.path)
            print(f"This is file path: {item.path}")
            print(f"THIS IS THE FILE CONTENT: {file_content}")
            decoded = base64.b64decode(file_content.content).decode("utf-8", errors="ignore")
            files.append({
                "path": item.path,
                "content": decoded
            })
        except Exception as e:
            print(f"Skipping {item.path}: {e}")
            continue
    return files

