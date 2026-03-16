# Hero Image Placeholder

This folder should contain your university's hero image (`hero.jpg` or `hero.webp`).

## Instructions

1. **Add Your Image:**
   - Place a high-resolution image (recommended 1200x600px or larger) in this folder
   - Name it `hero.jpg` or `hero.webp`
   - Supported formats: JPEG, WebP, PNG

2. **Image Guidelines:**
   - Wide aspect ratio (16:9) works best
   - Suggested subjects: campus landmarks, library, lecture halls, student life
   - Recommended resolution: 1200x600px minimum for crisp display on desktop and mobile

3. **Attribution:**
   If using a free/creative commons image, please note the source in this file. Some good sources:
   - Unsplash.com (free, no attribution required)
   - Pexels.com (free, no attribution required)
   - Pixabay.com (free, no attribution required)

## Current Placeholder

The hero section in `index.html` and other pages currently displays with a navy + gold gradient overlay. Once you add `hero.jpg`, it will display as a background image with the gradient overlay on top for readability.

## CSS Reference

The hero section styling is in `styles.css`:

```css
.hero {
    background: linear-gradient(135deg, rgba(26, 40, 73, 0.8) 0%, rgba(45, 62, 95, 0.6) 100%), 
                url('assets/hero.jpg') center/cover no-repeat;
}
```

Simply replace or overwrite `assets/hero.jpg` with your image file.

---

**Example Images to Try:**
- Academic campus scenes
- Library interiors
- Student collaboration spaces
- Outdoor campus grounds
- Research laboratory
- Digital/tech imagery (for modern universities)
