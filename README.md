# Beyond the Screen: A Deep Dive into Linux Accessibility for Developers

Slides for the talk presented at [DevConf.CZ 2026](https://devconf.cz/).

**Speaker:** Vojtěch Polášek (<vojtech.polasek@gmail.com>)

The actual video of the talk is [here](https://www.youtube.com/watch?v=jdF0TkZpMvk).

## Viewing the slides

Open `slides_final.html` in a web browser. The slides use the [W3C Slidy](https://www.w3.org/Talks/Tools/Slidy2/) framework — navigate with arrow keys, Page Up/Down, or Space.

## Building from source

The slides are written in Markdown and built with [pandoc](https://pandoc.org/):

```bash
bash build.sh
```

### Requirements

- pandoc

## Repository contents

- `slides_final.md` -- slide source in Markdown
- `slides_final.html` -- pre-built slides (self-contained, all resources embedded)
- `responsive.css` -- custom CSS for viewport fitting
- `viewport.html` -- viewport meta tag included in the HTML header
- `build.sh` -- build script
- `images/` -- slide images
- `demo/` -- GTK 4 accessibility demo application (good and bad versions) with screen recordings

## Demo application

The `demo/` directory contains a GTK 4 Python application demonstrating common accessibility issues and their fixes:

- `demo_bad.py` -- version with accessibility problems (unlabelled text field, icon-only button)
- `demo_good.py` -- fixed version using `Gtk.AccessibleProperty.LABEL` and `Gtk.AccessibleProperty.DESCRIPTION`

## License

The slide content and images are provided for educational purposes.
