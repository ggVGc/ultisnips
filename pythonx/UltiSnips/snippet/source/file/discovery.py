#!/usr/bin/env python3
# encoding: utf-8

"""Unified snippet file discovery for both loading and editing."""

from typing import Set, Optional

from UltiSnips import vim_helper
from UltiSnips.snippet.source.file.ulti_snips import find_all_snippet_files
from UltiSnips.snippet.source.file.snipmate import _snipmate_files_for


def find_all_snippet_files_for_filetype(
    ft: str, include_snipmate: Optional[bool] = None
) -> Set[str]:
    """Find all snippet files for a given filetype.

    This function provides a unified way to discover snippet files across both
    UltiSnips format (from UltiSnips/ directories) and SnipMate format (from
    snippets/ directories). This ensures consistency between which files are
    loaded at runtime and which files are shown by :UltiSnipsEdit!

    Args:
        ft: Filetype to search for (e.g., 'python', 'javascript', 'all')
        include_snipmate: Whether to include SnipMate format snippet files.
                         - None (default): Auto-detect from g:UltiSnipsEnableSnipMate
                         - True: Always include SnipMate files
                         - False: Only include UltiSnips format files

    Returns:
        Set of absolute normalized file paths to all matching snippet files.

    Examples:
        >>> # Auto-detect based on configuration
        >>> find_all_snippet_files_for_filetype('python')
        {'/home/user/.vim/UltiSnips/python.snippets',
         '/home/user/.vim/snippets/python.snippets'}

        >>> # Explicitly exclude SnipMate files
        >>> find_all_snippet_files_for_filetype('python', include_snipmate=False)
        {'/home/user/.vim/UltiSnips/python.snippets'}
    """
    all_files = set()

    # Always include UltiSnips format files
    all_files.update(find_all_snippet_files(ft))

    # Auto-detect SnipMate setting if not explicitly specified
    if include_snipmate is None:
        enable_snipmate = "1"  # Default value
        if vim_helper.eval("exists('g:UltiSnipsEnableSnipMate')") == "1":
            enable_snipmate = vim_helper.eval("g:UltiSnipsEnableSnipMate")
        include_snipmate = enable_snipmate == "1"

    # Include SnipMate format files if enabled
    if include_snipmate:
        all_files.update(_snipmate_files_for(ft))

    return all_files
