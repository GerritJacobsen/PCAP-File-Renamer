#!/usr/bin/env python3
"""
Rename PCAP files based on first and last packet timestamps.
Requires: scapy (pip install scapy)
"""

import os
import sys
from datetime import datetime
from pathlib import Path

try:
    from scapy.all import rdpcap, PcapReader
except ImportError:
    print("Error: scapy is not installed. Install it with: pip install scapy")
    sys.exit(1)


def get_pcap_timestamps(pcap_path):
    """Extract first and last packet timestamps from a pcap file."""
    try:
        # Use PcapReader for memory efficiency with large files
        with PcapReader(str(pcap_path)) as pcap:
            first_pkt = next(pcap)
            first_time = first_pkt.time
            
            last_time = first_time
            for pkt in pcap:
                last_time = pkt.time
        
        return first_time, last_time
    except Exception as e:
        print(f"Error reading {pcap_path}: {e}")
        return None, None


def format_timestamp(timestamp):
    """Convert Unix timestamp to human-readable format."""
    # Convert to float in case it's an EDecimal from Scapy
    dt = datetime.fromtimestamp(float(timestamp))
    return dt.strftime("%Y%m%d_%H%M")


def rename_pcap(pcap_path, dry_run=False, keep_original_name=False):
    """Rename a pcap file based on its packet timestamps."""
    first_time, last_time = get_pcap_timestamps(pcap_path)
    
    if first_time is None or last_time is None:
        return False
    
    first_str = format_timestamp(first_time)
    last_str = format_timestamp(last_time)
    
    # Create new filename
    directory = pcap_path.parent
    extension = pcap_path.suffix
    
    if keep_original_name:
        # Keep original name, replace spaces with underscores, remove extension
        original_name = pcap_path.stem.replace(' ', '_')
        new_name = f"{original_name}_{first_str}_to_{last_str}{extension}"
    else:
        new_name = f"{first_str}_to_{last_str}{extension}"
    
    new_path = directory / new_name
    
    # Handle name collisions
    counter = 1
    original_new_path = new_path
    while new_path.exists() and new_path != pcap_path:
        new_name = f"{first_str}_to_{last_str}_{counter}{extension}"
        new_path = directory / new_name
        counter += 1
    
    if new_path == pcap_path:
        print(f"  Skipped (already named correctly): {pcap_path.name}")
        return True
    
    if dry_run:
        print(f"  Would rename: {pcap_path.name}")
        print(f"           to: {new_path.name}")
    else:
        try:
            pcap_path.rename(new_path)
            print(f"  Renamed: {pcap_path.name}")
            print(f"       to: {new_path.name}")
        except Exception as e:
            print(f"  Error renaming {pcap_path.name}: {e}")
            return False
    
    return True


def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Rename PCAP files based on first and last packet timestamps"
    )
    parser.add_argument(
        "directory",
        nargs="?",
        default=".",
        help="Directory containing PCAP files (default: current directory)"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be renamed without actually renaming"
    )
    parser.add_argument(
        "--recursive",
        "-r",
        action="store_true",
        help="Process subdirectories recursively"
    )
    parser.add_argument(
        "--keep-name",
        "-k",
        action="store_true",
        help="Keep original filename prefix (spaces replaced with underscores)"
    )
    parser.add_argument(
        "--extensions",
        default="pcap,pcapng,cap",
        help="Comma-separated list of file extensions to process (default: pcap,pcapng,cap)"
    )
    
    args = parser.parse_args()
    
    directory = Path(args.directory)
    if not directory.exists():
        print(f"Error: Directory '{directory}' does not exist")
        sys.exit(1)
    
    if not directory.is_dir():
        print(f"Error: '{directory}' is not a directory")
        sys.exit(1)
    
    # Get list of extensions to process
    extensions = [f".{ext.strip().lstrip('.')}" for ext in args.extensions.split(",")]
    
    # Find all pcap files
    pcap_files = []
    if args.recursive:
        for ext in extensions:
            pcap_files.extend(directory.rglob(f"*{ext}"))
    else:
        for ext in extensions:
            pcap_files.extend(directory.glob(f"*{ext}"))
    
    if not pcap_files:
        print(f"No PCAP files found in {directory}")
        print(f"Looking for extensions: {', '.join(extensions)}")
        sys.exit(0)
    
    print(f"Found {len(pcap_files)} PCAP file(s) in {directory}")
    if args.dry_run:
        print("DRY RUN MODE - No files will be renamed")
    if args.keep_name:
        print("KEEP NAME MODE - Original filenames will be preserved as prefix")
    print()
    
    success_count = 0
    for pcap_file in sorted(pcap_files):
        # Show relative path if recursive
        if args.recursive:
            relative_path = pcap_file.relative_to(directory)
            print(f"Processing: {relative_path}")
        else:
            print(f"Processing: {pcap_file.name}")
        
        if rename_pcap(pcap_file, dry_run=args.dry_run, keep_original_name=args.keep_name):
            success_count += 1
        print()
    
    print(f"Successfully processed {success_count}/{len(pcap_files)} files")


if __name__ == "__main__":
    main()
