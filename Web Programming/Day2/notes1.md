# HTML Text Formatting & Basic Elements

## 1. Paragraph Tag (`<p></p>`)

- Used to write paragraphs in HTML.
- It is a block-level element.
- Takes the full available width.

```html
<p>This is a paragraph.</p>
```

## 2. Block-Level and Inline Elements

### Block-Level Elements
- Take up the full available width of their parent container.
- Start on a new line.
- Examples: `<p>`, `<div>`, `<h1>`, `<hr>`.

### Inline Elements
- Take up only the width required by their content.
- Do not start on a new line.
- Examples: `<b>`, `<i>`, `<strong>`, `<em>`, `<u>`, `<a>`.

## 3. HTML Text Formatting Tags

### 3.1 Bold Tag (`<b></b>`)
- Used to make text bold.
- Does not indicate additional importance.

```html
<b>This text is bold.</b>
```

### 3.2 Italic Tag (`<i></i>`)
- Used to display text in italic style.

```html
<i>This text is italic.</i>
```

### 3.3 Strong Tag (`<strong></strong>`)
- Indicates strong importance or urgency.
- Usually displays text in bold.
- Provides semantic meaning to browsers and assistive technologies.

```html
<strong>This text is important.</strong>
```

### 3.4 Emphasis Tag (`<em></em>`)
- Used to emphasize text.
- Usually displays text in italic style.
- Provides semantic meaning.

```html
<em>This text is emphasized.</em>
```

### 3.5 Underline Tag (`<u></u>`)
- Used to underline text.

```html
<u>This text is underlined.</u>
```

### 3.6 Mark Tag (`<mark></mark>`)
- Used to highlight text.
- Usually displays a yellow background.

```html
<mark>This text is highlighted.</mark>
```

### 3.7 Small Tag (`<small></small>`)
- Used to display text in a smaller font size.

```html
<small>This is small text.</small>
```

### 3.8 Delete Tag (`<del></del>`)
- Represents deleted text.
- Displays a strikethrough line.

```html
<del>This text is deleted.</del>
```

### 3.9 Insert Tag (`<ins></ins>`)
- Represents inserted or added text.
- Usually displays an underline.

```html
<ins>This text is inserted.</ins>
```

### 3.10 Subscript Tag (`<sub></sub>`)
- Displays text slightly below the normal text line.
- Commonly used in chemical formulas.

```html
H<sub>2</sub>O
```

**Output:** H₂O

### 3.11 Superscript Tag (`<sup></sup>`)
- Displays text slightly above the normal text line.
- Commonly used in mathematical expressions.

```html
10<sup>2</sup>
```

**Output:** 10²

## 4. HTML Line Break Tag (`<br>`)

- Used to break a line and move the following content to the next line.
- It is an inline element.
- It is a void element, so it does not require a closing tag.

```html
Hello World!<br>
Welcome to HTML.
```

## 5. HTML Horizontal Rule Tag (`<hr>`)

- Creates a horizontal line.
- Represents a thematic break between sections.
- It is a block-level, void element.

```html
<p>First Section</p>
<hr>
<p>Second Section</p>
```

## 6. HTML Anchor Tag (`<a></a>`)

- Used to create hyperlinks.
- Helps users navigate between webpages.
- Can link to external websites, email addresses, and sections within a webpage.

**Syntax:**

```html
<a href="https://www.google.com" target="_blank">
    Visit Google
</a>
```

### Important Attributes

**1. href**
- Stands for Hypertext Reference.
- Specifies the URL or destination of the link.

**2. target**
- Specifies where the linked page should open.

| Value | Description |
|---|---|
| _self | Opens in the same tab (default). |
| _blank | Opens in a new tab. |
| _parent | Opens in the parent frame. |
| _top | Opens in the full browser window. |

**Example:**

```html
<a href="https://www.instagram.com"
   target="_blank"
   rel="noopener noreferrer">
    Visit Instagram
</a>
```

## 7. Important HTML Concepts

- HTML tags define the structure and meaning of webpage content.
- HTML attributes provide additional information about elements.
- Block-level elements generally start on a new line.
- Inline elements generally occupy only the required content width.
- Void elements do not require closing tags, e.g. `<br>` and `<hr>`.
- Semantic tags like `<strong>` and `<em>` provide meaning in addition to visual formatting.

---

# Practical Task: Create Your Self-Introduction Webpage

## Task Description

Create a simple HTML webpage that introduces yourself.

### Requirements

1. Add a main heading with your name.
2. Write a short paragraph introducing yourself.
3. Use bold and italic tags to highlight important information.
4. Add your educational background.
5. Add your hobbies and interests.
6. Use `<hr>` to separate different sections.
7. Use `<br>` wherever a line break is required.
8. Use `<mark>` to highlight something important.
9. Add social media profile links using the anchor tag.
10. Make social media links open in a new tab using `target="_blank"`.

### Social Media Links to Include

- Instagram
- LinkedIn
- GitHub
- Facebook

### Bonus Challenge

- Add your profile picture using the `<img>` tag.
- Add your favorite quote using the `<blockquote>` tag.
- Use subscript and superscript tags.
- Add an email link using `mailto:`.

**Goal:** Practice HTML headings, paragraphs, text formatting, attributes, hyperlinks, and basic webpage structure by building your own introduction page.