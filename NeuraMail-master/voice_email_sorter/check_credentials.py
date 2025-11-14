"""
Helper script to check if credentials.json exists and provide setup instructions.
"""

import os
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

def check_credentials():
    """Check if credentials.json exists and provide instructions."""
    
    console.print("\n" + "="*70)
    console.print(Panel.fit(
        "[bold cyan]🔍 Checking for credentials.json[/bold cyan]",
        border_style="cyan"
    ))
    
    if os.path.exists('credentials.json'):
        console.print("[green]✅ credentials.json found![/green]")
        console.print("[green]You're ready to run the application.[/green]\n")
        return True
    else:
        console.print("[red]❌ credentials.json not found![/red]\n")
        
        instructions = Text()
        instructions.append("To get your credentials.json file:\n\n", style="bold yellow")
        instructions.append("1. ", style="bold")
        instructions.append("Go to Google Cloud Console:\n", style="cyan")
        instructions.append("   https://console.cloud.google.com/\n\n", style="dim")
        
        instructions.append("2. ", style="bold")
        instructions.append("Create a new project (or select existing)\n\n", style="cyan")
        
        instructions.append("3. ", style="bold")
        instructions.append("Enable Gmail API:\n", style="cyan")
        instructions.append("   APIs & Services > Library > Search 'Gmail API' > Enable\n\n", style="dim")
        
        instructions.append("4. ", style="bold")
        instructions.append("Configure OAuth Consent Screen:\n", style="cyan")
        instructions.append("   APIs & Services > OAuth consent screen\n", style="dim")
        instructions.append("   - Choose 'External'\n", style="dim")
        instructions.append("   - Add your email as test user\n", style="dim")
        instructions.append("   - Add scopes: gmail.modify, gmail.send, gmail.compose\n\n", style="dim")
        
        instructions.append("5. ", style="bold")
        instructions.append("Create OAuth Credentials:\n", style="cyan")
        instructions.append("   APIs & Services > Credentials > Create Credentials > OAuth client ID\n", style="dim")
        instructions.append("   - Application type: Desktop app\n", style="dim")
        instructions.append("   - Download the JSON file\n\n", style="dim")
        
        instructions.append("6. ", style="bold")
        instructions.append("Save the downloaded file as 'credentials.json' in this folder\n\n", style="cyan")
        
        instructions.append("📖 ", style="bold")
        instructions.append("For detailed instructions, see: SETUP_CREDENTIALS.md\n", style="dim")
        
        console.print(Panel(instructions, border_style="yellow", title="Setup Required"))
        
        console.print("\n[dim]Current directory:[/dim] [cyan]" + os.getcwd() + "[/cyan]\n")
        
        return False

if __name__ == "__main__":
    check_credentials()

