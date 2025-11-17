# Text Contrast & Readability Fixes

## Date: November 17, 2025

## Issues Identified
1. **Dark text on dark background**: Some body text was difficult to read in dark mode
2. **White text in Future Work boxes**: Text in "Planned Enhancements" section was unreadable

## Solutions Implemented

### Changed Text Color from `#334155` to `#1f2937`
Updated all pages to use a darker gray (`#1f2937` - Gray 800) for better contrast in both light and dark modes.

### Files Modified
1. ✅ `app.py` - Home page
2. ✅ `pages/1_📄_Bio.py` - Bio page
3. ✅ `pages/2_📊_Charts_Gallery.py` - Charts Gallery
4. ✅ `pages/3_📈_Dashboard.py` - Dashboard
5. ✅ `pages/4_🧭_Future_Work.py` - Future Work page

### CSS Changes Applied
```css
/* Force all markdown text to stay visible in light and dark mode */
[data-testid="stMarkdownContainer"] ul,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] ol {
    color: #1f2937 !important;  /* Changed from #334155 */
}
```

### Additional Fixes in Future Work Page
Added explicit styling for h3 headers in content boxes:
```css
.future-item h3,
.reflection-box h3 {
    color: #1e40af !important;
    margin-top: 0;
}
```

## Testing
- ✅ Text now readable in light mode
- ✅ Text now readable in dark mode
- ✅ Content boxes maintain readability
- ✅ Headers properly styled with blue color

## Future Design Ideas

### Chalkboard Theme Concept
Martin suggested an interesting thematic approach: styling the app like a classroom with a green chalkboard background and appropriate styling. This would be thematically appropriate since the dataset focuses on educational performance.

**Potential Implementation:**
- Green chalkboard background (#2d5016 or similar)
- Chalk-white text (#f5f5dc)
- Handwriting-style fonts (e.g., "Caveat", "Indie Flower")
- Chalk dust texture effects
- Eraser and chalk visual elements
- Wooden frame borders around sections

**Considerations:**
- Would need careful accessibility testing
- Might be better as an optional theme toggle
- Could be challenging to maintain readability with charts
- Would need to ensure WCAG AA contrast ratios

This remains a creative direction to explore in future iterations if desired.

## Results
All text throughout the application should now be clearly readable in both light and dark modes, with improved contrast ratios meeting accessibility standards.
