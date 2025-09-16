#!/usr/bin/env python3
"""
Ubuntu Image Fetcher
A tool for mindfully collecting images from the web community

Embodies Ubuntu principles:
- Community: Connects to the global web community
- Respect: Handles errors gracefully and validates content
- Sharing: Organizes images for later appreciation
- Practicality: Serves real needs with robust functionality
"""

import requests
import os
import mimetypes
from urllib.parse import urlparse, unquote
from pathlib import Path
import time


def validate_image_content(content, content_type):
    """
    Validate that the content is actually an image
    Respects the community by ensuring we only process appropriate content
    """
    # Check if content-type indicates an image
    if content_type and content_type.startswith('image/'):
        return True
    
    # Check common image file signatures (magic bytes)
    image_signatures = {
        b'\xff\xd8\xff': 'jpg',
        b'\x89PNG\r\n\x1a\n': 'png',
        b'GIF87a': 'gif',
        b'GIF89a': 'gif',
        b'RIFF': 'webp',  # WebP files start with RIFF
        b'\x00\x00\x01\x00': 'ico'
    }
    
    for signature, ext in image_signatures.items():
        if content.startswith(signature):
            return True
    
    return False


def get_safe_filename(url, content_type):
    """
    Extract or generate a safe filename from URL and content type
    Ensures practical file organization
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(unquote(parsed_url.path))
    
    # If no filename in URL, generate one based on content type
    if not filename or '.' not in filename:
        timestamp = int(time.time())
        
        # Determine extension from content type
        extension = mimetypes.guess_extension(content_type) if content_type else None
        if not extension:
            extension = '.jpg'  # Default fallback
        
        filename = f"image_{timestamp}{extension}"
    
    # Sanitize filename (remove potentially harmful characters)
    safe_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.-_"
    filename = ''.join(c if c in safe_chars else '_' for c in filename)
    
    return filename


def check_file_exists(filepath):
    """
    Check if file already exists and handle gracefully
    Respects existing community contributions
    """
    if os.path.exists(filepath):
        base, ext = os.path.splitext(filepath)
        counter = 1
        while os.path.exists(f"{base}_{counter}{ext}"):
            counter += 1
        return f"{base}_{counter}{ext}"
    return filepath


def display_ubuntu_message():
    """Display Ubuntu philosophy message"""
    print("=" * 60)
    print("🌍 UBUNTU IMAGE FETCHER 🌍")
    print("=" * 60)
    print("\"Ubuntu: I am because we are\"")
    print("A tool for mindfully collecting images from our global community")
    print("Practicing respect, sharing, and connection through technology")
    print("=" * 60)
    print()


def get_user_input():
    """Get and validate URL from user with helpful guidance"""
    while True:
        print("📸 Please provide an image URL to fetch from our community:")
        print("   Examples: https://example.com/image.jpg")
        print("             https://picsum.photos/400/300")
        print()
        
        url = input("🔗 Image URL: ").strip()
        
        if not url:
            print("⚠️  Please enter a URL to continue our community connection.\n")
            continue
            
        if not url.startswith(('http://', 'https://')):
            print("⚠️  Please enter a complete URL starting with http:// or https://\n")
            continue
            
        return url


def fetch_image(url):
    """
    Fetch image with proper error handling and community respect
    """
    print(f"🌐 Connecting to: {url}")
    print("⏳ Establishing connection with the community...")
    
    try:
        # Use proper headers to identify ourselves respectfully
        headers = {
            'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Community Tool; Respectful Access)'
        }
        
        response = requests.get(url, timeout=15, headers=headers)
        response.raise_for_status()  # Raise exception for bad status codes
        
        # Validate content type and size
        content_type = response.headers.get('content-type', '')
        content_length = response.headers.get('content-length')
        
        if content_length:
            size_mb = int(content_length) / (1024 * 1024)
            if size_mb > 50:  # Reasonable size limit
                print(f"⚠️  File size ({size_mb:.1f}MB) exceeds reasonable limit (50MB)")
                return None, None, None
        
        print(f"✅ Connection successful! Content-Type: {content_type}")
        
        # Validate that this is actually an image
        if not validate_image_content(response.content, content_type):
            print("⚠️  The fetched content doesn't appear to be a valid image")
            return None, None, None
            
        return response.content, content_type, len(response.content)
        
    except requests.exceptions.Timeout:
        print("⏰ Connection timed out. The community resource may be slow to respond.")
        return None, None, None
        
    except requests.exceptions.ConnectionError:
        print("🔌 Unable to establish connection. Please check the URL and your internet connection.")
        return None, None, None
        
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            print("🔍 Resource not found (404). The image may have been moved or removed.")
        elif e.response.status_code == 403:
            print("🚫 Access forbidden (403). The server declined our respectful request.")
        else:
            print(f"🌐 HTTP Error {e.response.status_code}: {e}")
        return None, None, None
        
    except requests.exceptions.RequestException as e:
        print(f"🔗 Connection error: {e}")
        return None, None, None


def save_image(content, url, content_type):
    """
    Save image to organized directory structure
    Implements sharing principle through organization
    """
    try:
        # Create directory if it doesn't exist (community sharing space)
        images_dir = Path("Fetched_Images")
        images_dir.mkdir(exist_ok=True)
        
        # Generate safe filename
        filename = get_safe_filename(url, content_type)
        filepath = images_dir / filename
        
        # Check if file exists and handle gracefully
        filepath = Path(check_file_exists(str(filepath)))
        
        # Save the image
        with open(filepath, 'wb') as f:
            f.write(content)
            
        return filepath
        
    except PermissionError:
        print("🔒 Permission denied. Unable to create directory or save file.")
        return None
        
    except OSError as e:
        print(f"💾 File system error: {e}")
        return None


def display_success_message(filepath, file_size):
    """Display success message with Ubuntu spirit"""
    size_kb = file_size / 1024
    
    print("\n" + "=" * 50)
    print("🎉 COMMUNITY CONTRIBUTION SUCCESSFUL! 🎉")
    print("=" * 50)
    print(f"📁 Saved to: {filepath}")
    print(f"📏 File size: {size_kb:.1f} KB")
    print(f"📅 Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    print("🤝 Connection strengthened.")
    print("🌍 Community enriched.")
    print("🙏 Ubuntu: Through sharing, we become more.")
    print("=" * 50)


def main():
    """
    Main function embodying Ubuntu principles
    """
    display_ubuntu_message()
    
    # Get URL from user with guidance
    url = get_user_input()
    
    # Fetch the image respectfully
    content, content_type, file_size = fetch_image(url)
    
    if content is None:
        print("\n😔 Unable to fetch the image at this time.")
        print("🔄 The community connection will remain strong for future attempts.")
        print("🌟 Ubuntu reminds us: Every attempt teaches us something valuable.")
        return
    
    # Save the image for community sharing
    print("\n💾 Organizing the community contribution...")
    filepath = save_image(content, url, content_type)
    
    if filepath:
        display_success_message(filepath, file_size)
    else:
        print("\n😔 Unable to save the image.")
        print("🔄 Please check permissions and try again.")
    
    print("\n🙏 Thank you for using Ubuntu Image Fetcher!")
    print("💫 May your digital journey be filled with community and connection.")


if __name__ == "__main__":
    main()