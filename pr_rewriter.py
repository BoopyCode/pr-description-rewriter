#!/usr/bin/env python3
"""PR Description Rewriter - Because 'fixed stuff' isn't helpful"""

import sys
import random

# The magic sauce: templates that sound better than 'idk, it works now'
TEMPLATES = [
    "What changed: {changes}\nWhy: Because the old way was like trying to microwave a metal fork\nTesting: {testing}",
    "Before: {before}\nAfter: {after}\nImpact: {impact}\n\n(Yes, I actually tested this)",
    "Problem: {problem}\nSolution: {solution}\nRisks: {risks}\n\nTL;DR: It's not on fire anymore"
]

# Placeholder suggestions - because 'stuff' isn't descriptive
PLACEHOLDERS = {
    "changes": ["Refactored the spaghetti code", "Fixed the bug that only appeared on Tuesdays", "Optimized the slow part"],
    "testing": ["Tested with actual data", "Manual testing complete", "Automated tests pass"],
    "before": ["Code was broken", "Performance was terrible", "It didn't work"],
    "after": ["Code works now", "Performance improved", "It actually works"],
    "impact": ["Users can login again", "Page loads faster", "No more error emails"],
    "problem": ["The bug that haunted our dreams", "The performance issue", "The thing that was broken"],
    "solution": ["Rewrote the problematic part", "Added proper error handling", "Fixed the logic"],
    "risks": ["None, unless you liked the bug", "Low, but test thoroughly", "Should be fine, famous last words"]
}

def rewrite_pr(original_desc):
    """Turns 'fix bug' into something humans can understand"""
    
    if not original_desc or original_desc.strip() == "":
        print("\n🤦 No description provided. Classic.")
        original_desc = "fix bug"
    
    print(f"\nOriginal (sigh): {original_desc}")
    
    # Pick a random template
    template = random.choice(TEMPLATES)
    
    # Fill it with random (but better than nothing) content
    result = template
    for key in PLACEHOLDERS:
        if f"{{{key}}}" in template:
            result = result.replace(f"{{{key}}}", random.choice(PLACEHOLDERS[key]))
    
    return result

def main():
    """Main function - because every script needs one"""
    
    print("\n🔧 PR Description Rewriter")
    print("Turns 'fix bug' into actual English\n")
    
    # Get input from command line or prompt
    if len(sys.argv) > 1:
        original = " ".join(sys.argv[1:])
    else:
        original = input("Paste the original PR description (or just hit enter): ")
    
    # Work our magic
    improved = rewrite_pr(original)
    
    print("\n✨ Improved version (copy this):")
    print("-" * 40)
    print(improved)
    print("-" * 40)
    print("\n🎉 Your reviewers will actually know what changed now!")

if __name__ == "__main__":
    main()
