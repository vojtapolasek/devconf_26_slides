# Beyond the Screen: A Deep Dive into Linux Accessibility for Developers

**DevConf.CZ 2026**

* **Speaker:** Vojtěch Polášek

* <vojtech.polasek@gmail.com>

----

## About the speaker

* working at Red Hat as a software engineer in RHEL Security Compliance

* working on [Vojtux](https://github.com/vojtapolasek/vojtux) project; Accessible Fedora Mate remix

* Recording from Fosdem 2024 where me and Lukáš tyrychtr talk about desktop accessibility in general is at [this link](https://mirror.as35701.net/video.fosdem.org/2024/ua2118/fosdem-2024-2949-enhancing-linux-accessibility-a-unified-approach.av1.webm)

----

## **The Sound of Software**

![A black screen with a visual representation of a sound wave form in the middle, covering most of the slide](images/2.png)

* **The Screen Reader Reality:** Interaction without visual feedback.
* **The Question:** If the screen is off, does your application still exist?
* **The Mission:** Moving from pixels to semantics.

----

## **Linear vs. Spatial**

![Two panes contrasting two approaches to interaction with UI. Left Side (Visual UI): A screenshot of a complex dashboard with scattered widgets. An icon of an eye scanning randomly. Right Side (AT UI): A single vertical pipe/stream of text boxes. An icon of a person walking through a narrow tunnel](images/3.png)

| **Visual UI (Spatial)** | **Assistive Tech UI (Linear)** |
| :--- | :--- |
| 2D Layout & Proximity | 1D Sequential Stream |
| Scanning & "Glancing" | Tunnel Navigation |
| Instant Context | Context via Hierarchy |

* **Constraint:** You can only interact with **one object at a time.**

----

## **How does Orca know what is going on?**

![A diagram titled GTK 4 Focus Event Accessibility Stack showing four columns: a GTK 4 Application with a file manager window where the user focuses a control, a GtkATContext accessibility backend emitting ACCESSIBLE_STATE_FOCUSED, a GtkAtSpiContext bridge serializing it as object:state-changed:focused over AT-SPI D-Bus, and a Screen Reader column where Orca receives the event and queries accessible role, name, description, and states, outputting to speech and braille](images/4.png)

1.  **Application:** (GTK, Qt, Electron, etc.)
2.  **The Registry:** D-Bus communication.
3.  **AT-SPI:** Assistive Technology Service Provider Interface.
4.  **The Client:** Orca Screen Reader / Magnifiers / Braille Displays.

> **Key Concept:** If it’s not in the AT-SPI tree, it doesn’t exist for the user.

----

## **The "Accessibility Smells" Checklist**

![Icon:A nose/scent icon](images/6.png)

* **Mystery Meat:** Buttons with icons but no text/labels.
* **The Focus Trap:** Modals or menus you can enter but never leave via keyboard.
* **The Silent Update:** Status changes (e.g., "Saved") that don't trigger an announcement.
* **Keyboard Divorce:** Features that physically require a mouse-click to trigger.

----

## **Demo: The Semantic Tree**

What scents do you smell here?

<video controls style="max-width:100%;width:720px;height:auto;">
  <source src="demo/demo_bad.webm" type="video/webm">
</video>

---

## **Demo cont: fixed version**

<video controls style="max-width:100%;width:720px;height:auto;">
  <source src="demo/demo_good.webm" type="video/webm">
</video>

----

## *Was the fix difficult?** Fix 1: Text field

```diff
--- demo_bad.py	2026-06-04 11:12:12.765872324 +0200
+++ demo_good.py	2026-06-04 11:12:24.894830101 +0200
@@ -35,5 +35,11 @@
 
-        # Text field with NO label — accessibility problem
+        # Text field with label — accessibility fix
         unlabelled_entry = Gtk.Entry()
         unlabelled_entry.set_hexpand(True)
+        unlabelled_entry.update_property(
+            [Gtk.AccessibleProperty.LABEL], ["Email Label"]
+        )
+        unlabelled_entry.update_property(
+            [Gtk.AccessibleProperty.DESCRIPTION], ["Email Description"]
+        )
         box.append(unlabelled_entry)
```

----

## *Was the fix difficult?** Fix 2: Button

```diff
--- demo_bad.py	2026-06-04 11:12:12.765872324 +0200
+++ demo_good.py	2026-06-04 11:12:24.894830101 +0200
@@ -52,7 +58,14 @@
 
-        # Button with icon but NO label — accessibility problem
+        # Button with icon label — accessibility fix
         ok_button = Gtk.Button()
         ok_button.set_icon_name("object-select")
+        ok_button.update_property(
+            [Gtk.AccessibleProperty.LABEL], ["OK Label"]
+        )
+        ok_button.update_property(
+            [Gtk.AccessibleProperty.DESCRIPTION], ["OK Description"]
+        )
         ok_button.connect("clicked", lambda _: self.close())
         button_box.append(ok_button)
+
         box.append(button_box)
```

----

## **The Terminal Paradox**

![Two terminal panes one on the left, one on the right. The left pane shows an ls -l command output, emphasizing structured lines of text. The right pane shows a htop output, emphasizing its dashboard-like style](images/7.png)

* **CLI (Standard Output):** Naturally accessible, structured text, easy to parse.
* **TUI (Terminal User Interface):**
    * The "ASCII Art" problem: `[####---]` is gibberish to a screen reader.
    * The Cursor Problem: If the cursor doesn't follow the action, the AT is lost.
    * **Reality:** Complex `ncurses` layouts are often less accessible than GUI counterparts.

----

## **AI is Not the Ultimate Solution**

![A visualization contrasting the fragile nature of an AI Proxy with the reliability of a Deterministic Connection. The left side, labeled "AI PROXY: NONDETERMINISTIC," shows a screenshot of a complex Graphical User Interface (GUI) featuring multiple custom icon buttons. Chaotic, purple-and-red-colored bounding boxes are superimposed over the interface, misidentifying objects or showing low confidence (e.g., "Guess: Save (65%)", "Maybe: Delete?"). A large, translucent 'Thinking...' or loading spinner icon is overlayed in the center of the chaotic view, symbolizing latency. The right side, sharply contrasted and labeled "AT-SPI: DETERMINISTIC," displays a clean screenshot of a D-Bus hierarchy tree view. The tree nodes are precisely labeled and expanded: /org/a11y/atspi/accessible/123 -> role:push button, name:Save, state:sensitive. A clean green label with white text points to this tree, reading "VERIFIED DIRECT." The overall lighting is focused and functional, emphasizing reliability over guess work](images/8.png)

* **The Hype:** "AI agents will just 'see' the GUI and navigate for the user."
* **The Nondeterminism Problem:** * 99% accuracy = 1% failure.
    * Navigation requires **determinism**, not "best guesses."
* **The Latency Tax:** AT users need millisecond feedback, not a "thinking" delay.
* **The Verdict:** AI is a **Co-pilot** (for alt-text/tests), not a replacement for a programmatic interface.

----

## **The Developer’s Toolkit**

![A focused close-up photograph of a hand actively performing "The 30-Second Test." The main focus is on a hand (neutral tone, perhaps a dark gray sleeve) gripping a standard black USB-C or USB-A mouse cable. The connector is visibly being pulled away from the side port of a dark matte developer laptop. The laptop is open, and its screen is visible but slightly blurred in the background, showing a technical terminal interface or an IDE. The desk surface is a simple, dark, non-distracting texture (like dark wood or industrial laminate). The lighting is precise, functional, and realistic, like focused task lighting on an engineer's workbench, completely devoid of the "sunny" aesthetic. Superimposed bold text in the upper right quadrant reads "THE 30-SECOND TEST."](images/9.png)

* **The 30-Second Test:** Unplug your mouse. Can you finish the task?
* [**Accerciser:**](https://gitlab.gnome.org/GNOME/accerciser) Inspect your application's AT-SPI tree.
    * [**dogtail**](https://pypi.org/project/dogtail/) might be simpler to use
* **The Goal:** Programmatic UI, not just visual UI.

----

## **Conclusion**

* **It’s not a "Bonus":** It is a baseline engineering requirement.
* **Professionalism over Empathy:** Do it because your code should be complete, not because you want to feel like a hero.
* **Final Word:** If your UI isn't programmatic, it’s broken.

----

## **Q&A**

* **email**: <vojtech.polasek@gmail.com>

* **Github**: [vojtapolasek](https://github.com/vojtapolasek)

* **source of these slides**: <https://github.com/vojtapolasek/devconf_26_slides>


