# Live Mode - Floating Chatbot Implementation

## What Changed

Live Mode has been completely redesigned as a **real college website** with a **floating chatbot assistant** in the bottom-right corner.

---

## New Features

### 1. Real College Website Content

**Sections:**
- Hero Banner - College Institute branding
- About Us - University information, campus details, student community
- Academic Programs - Engineering, Management, Medical, Science programs
- Contact Information - Address, phone, email, admissions enquiry

### 2. Floating Chatbot Assistant

**Location:** Bottom-right corner (💬 icon)

**Features:**
- Click the floating button to open chatbot popup
- Popup appears above the button (420px wide, 600px tall)
- Close button (×) in popup header

### 3. Chatbot Popup Contents

**FAQ Section:**
- 6 pre-defined question chips:
  - "What objects are in the image?"
  - "What is the main subject?"
  - "What colors are visible?"
  - "Describe the scene"
  - "Is there any text?"
  - "What is happening?"
- Click any FAQ to prefill the question input

**Image Upload:**
- Upload area inside the popup
- Upload button
- Status message
- Auto-generated topic suggestions (4 chips) after upload

**Chat Interface:**
- Chatbot history display (200px height)
- Question input textarea
- Send button (full width)

---

## User Flow

1. User visits Live Mode → sees college website
2. User clicks floating 💬 button → chatbot popup opens
3. User can:
   - Click FAQ chip → question prefills
   - Upload image → get topic suggestions
   - Click topic chip → question prefills
   - Type question → send → get answer
4. User clicks × → popup closes

---

## Files Modified

| File | Changes |
|------|---------|
| `ui/live_styles.py` | Added floating button, popup modal, FAQ chips, college sections CSS |
| `ui/live_components.py` | Replaced with real college content (hero, about, programs, contact) |
| `ui/live_event_handlers.py` | Added FAQ handler, chatbot toggle, open/close functions |
| `ui/live_interface.py` | Complete rebuild - college website + floating chatbot popup |

---

## Research Mode

**Completely untouched** - all original functionality preserved:
- `ui/interface.py` - unchanged
- `ui/event_handlers.py` - unchanged
- `ui/components.py` - unchanged
- `ui/styles.py` - unchanged

---

## How to Test

```bash
python app.py
```

Then:
1. Go to `http://localhost:7860`
2. Click **Live Mode** tab
3. Scroll through college website content
4. Click the **💬 floating button** (bottom-right)
5. Try FAQs, upload image, ask questions
6. Click **×** to close popup
7. Switch to **Research Mode** tab to verify it still works

---

## Design Highlights

### Floating Button
- 64x64px circular button
- Gradient background (primary → accent)
- Hover: scales to 1.1x
- Fixed position: bottom-right corner
- z-index: 1000

### Popup Modal
- 420px × 600px
- Appears above button
- White background with shadow
- Gradient header
- Scrollable content area
- Responsive (mobile-friendly)

### FAQ Chips
- White background with primary border
- Hover: fills with primary color, white text
- Small, rounded design
- 6 common questions

### College Sections
- Clean white cards
- Rounded corners
- Subtle shadows
- Program cards with accent border
- Professional typography

---

## Model Upgrade (Optional)

For better answers, set environment variable:

```bash
VQA_MODEL_NAME=Salesforce/blip-vqa-capfilt-large
```

This is a drop-in replacement with better accuracy.

---

## Deployment to Hugging Face

Upload all files maintaining folder structure. The app will show:
- **Live Mode** (default) - College website with floating chatbot
- **Research Mode** - Original interface

Both modes work independently and share the same VQA engine.

---

## Summary

Live Mode is now a **production-ready college website** with a **professional floating chatbot assistant**. Users can browse college information and access the AI assistant on-demand via the floating button. Research Mode remains completely unchanged for academic/development use.
