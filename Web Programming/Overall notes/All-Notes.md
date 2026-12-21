# Day 1 - Introduction to HTML

## 1. VS Code Extensions

### Emmet
- Emmet is a built-in toolkit in VS Code that helps developers write HTML and CSS code faster.
- It provides automatic code completion and abbreviations.
- It reduces the amount of code we need to type.

### Live Server
- Live Server is a VS Code extension.
- It is used to preview HTML files in a browser.
- Automatically refreshes the browser when changes are saved in the HTML file.

---

## 2. What is a Tag?

- A tag is a keyword enclosed within angle brackets (`< >`).
- Tags are used to define HTML elements.
- Most HTML elements have an opening tag and a closing tag.

**Example:**
```html
<p>Hello World!</p>
```

- `<p>` - Opening tag
- `Hello World!` - Content
- `</p>` - Closing tag

---

## 3. Head Tag (`<head>`)

- The head tag contains information about the HTML document.
- It stores metadata (data about the document).
- Information inside the head tag is generally not displayed directly on the webpage.

**Example:**
```html
<head>
    <meta charset="UTF-8">
    <title>My First Website</title>
</head>
```

## 4. Title Tag (`<title>`)

- The title tag defines the title of an HTML document.
- The title appears on the browser tab.
- It is written inside the head tag.

**Example:**
```html
<head>
    <title>My First Website</title>
</head>
```

---

## 5. What is HTML?

**HTML stands for HyperText Markup Language.**

HTML is the standard markup language used to create and structure webpages.

### Understanding the Three Words

#### 1. HyperText
- HyperText refers to text that contains links.
- These links connect one webpage or section to another.
- The anchor (`<a>`) tag is used to create hyperlinks.

**Example:**
```html
<a href="https://www.google.com">Visit Google</a>
```

#### 2. Markup
- Markup means using tags enclosed within angle brackets to define and structure content.
- Tags tell the browser how different parts of the content should be interpreted and displayed.

**Examples:**
```html
<h1>This is a heading</h1>
<p>This is a paragraph.</p>
```

#### 3. Language
- HTML follows a defined set of rules and syntax.
- Browsers understand these rules and render the webpage accordingly.

---

## 6. HTML Elements and Attributes

### HTML Elements
- An HTML element generally consists of an opening tag, content, and a closing tag.

**Example:**
```html
<p>Hello World!</p>
```

### Void Elements
- Void elements do not require closing tags.
- They cannot contain child content.

**Examples:**
- `<br>`
- `<hr>`
- `<img>`
- `<input>`

### HTML Attributes
- Attributes provide additional information about HTML elements.
- They are generally written inside the opening tag.

**Example:**
```html
<a href="https://www.google.com">Google</a>
<img src="image.jpg" alt="My Image">
```

Here:
- `href` specifies the destination of a link.
- `src` specifies the image source.
- `alt` provides alternative text for an image.

---

## 7. Why HTML?

- HTML is used to create the structure of webpages.
- It organizes content using headings, paragraphs, images, links, tables, and other elements.
- It provides a standard format that web browsers can understand and render.
- HTML documents can be transferred over the internet using HTTP or HTTPS.

**Important:** HTML stands for HyperText Markup Language. It is not a protocol for transferring data.

---

## 8. HTTP and HTTPS

### HTTP
- HTTP stands for HyperText Transfer Protocol.
- It is used for communication and transferring resources between web browsers and web servers.
- It does not provide encryption by itself.

### HTTPS
- HTTPS stands for HyperText Transfer Protocol Secure.
- It is the secure version of HTTP.
- It uses encryption (TLS) to protect communication between the browser and server.

**Remember:**
- HTTP = HyperText Transfer Protocol
- HTTPS = HyperText Transfer Protocol Secure

---

## 9. Block-Level Elements

- Block-level elements generally start on a new line.
- They occupy the full available width of their parent container by default.
- They can contain other block-level and inline elements, depending on HTML rules.

### Examples
- `<h1>` to `<h6>`
- `<p>`
- `<div>`
- `<section>`
- `<header>`
- `<footer>`

**Example:**
```html
<h1>This is a heading</h1>
<p>This is a paragraph.</p>
<div>This is a division.</div>
```

**Note:** CSS can change the default display behavior of HTML elements.

---

## 10. SEO (Search Engine Optimization)

- SEO stands for Search Engine Optimization.
- It is the process of improving a website's visibility in search engine results.
- Proper HTML structure helps search engines understand webpage content.

### Importance of the H1 Tag
- The `<h1>` tag represents the main heading of a webpage or section.
- It helps communicate the main topic of the content.
- Search engines use headings as one of several signals to understand page structure.
- Even if you reduce the visual size of an H1 using CSS, it remains an H1 element in HTML.

**Example:**
```html
<h1 style="font-size: 16px;">
    Welcome to My Website
</h1>
```

**Remember:** Changing the font size using CSS does not change the semantic meaning of an HTML tag.

---

# Day 1 - Quick Revision

| Topic | Important Point |
|---|---|
| Emmet | Helps write HTML and CSS faster |
| Live Server | Previews live changes in the browser |
| Tag | Keyword enclosed in angle brackets |
| Head | Contains document metadata |
| Title | Defines the browser tab title |
| HTML | HyperText Markup Language |
| HyperText | Text containing links |
| Markup | Tags used to structure content |
| Attributes | Provide additional information |
| HTTP | HyperText Transfer Protocol |
| HTTPS | Secure version of HTTP |
| Block-Level | Generally occupies the full available width |
| SEO | Search Engine Optimization |
| H1 | Main heading of the page or section |

---

## Practice Task - Day 1

1. Create your first HTML file named `index.html`.
2. Add the basic HTML document structure.
3. Add a title to your webpage.
4. Write one H1 heading.
5. Write two paragraphs.
6. Add a hyperlink to Google.
7. Add an image using the `<img>` tag.
8. Open the webpage using Live Server.

### Goal
Understand the basic concepts of HTML, tags, elements, attributes, document structure, HTTP/HTTPS, and block-level elements.

# Day 2 - HTML Elements and Text Formatting

## 1. Paragraph Tag (`<p></p>`)

- Used to write paragraphs in HTML.
- It is a block-level element.
- It generally occupies the full available width of its parent container.
- Browsers automatically add some space before and after paragraphs.

**Example:**
```html
<p>This is my first paragraph.</p>
<p>This is my second paragraph.</p>
```

---

## 2. Block-Level and Inline Elements

### Block-Level Elements
- Generally start on a new line.
- Occupy the full available width of their parent container by default.
- Examples: `<p>`, `<div>`, `<h1>`, `<hr>`.

**Example:**
```html
<h1>Welcome</h1>
<p>This is a paragraph.</p>
```

### Inline Elements
- Occupy only the width required by their content.
- Do not normally start on a new line.
- Examples: `<b>`, `<i>`, `<strong>`, `<em>`, `<u>`, `<a>`.

**Example:**
```html
<p>
    This is <b>bold</b> and this is <i>italic</i>.
</p>
```

---

## 3. HTML Text Formatting Tags

These tags are used to format text and provide meaning to different parts of the content.

### 3.1 Bold Tag (`<b></b>`)
- Used to display text in bold.
- Does not indicate additional importance.

**Example:**
```html
<b>This text is bold.</b>
```

### 3.2 Italic Tag (`<i></i>`)
- Used to display text in italic style.

**Example:**
```html
<i>This text is italic.</i>
```

### 3.3 Strong Tag (`<strong></strong>`)
- Indicates that the text has strong importance, seriousness, or urgency.
- Usually displays text in bold.
- Provides semantic meaning to browsers and assistive technologies.
- Can help search engines understand content, but does not automatically improve SEO rankings.

**Example:**
```html
<strong>This is important information.</strong>
```

### 3.4 Emphasis Tag (`<em></em>`)
- Used to emphasize a particular word or sentence.
- Usually displays text in italic style.
- Provides semantic meaning.

**Example:**
```html
<em>This text is emphasized.</em>
```

### 3.5 Underline Tag (`<u></u>`)
- Used to underline text.

**Example:**
```html
<u>This text is underlined.</u>
```

### 3.6 Mark Tag (`<mark></mark>`)
- Used to highlight text.
- Usually displays a yellow background.

**Example:**
```html
<mark>This text is highlighted.</mark>
```

### 3.7 Small Tag (`<small></small>`)
- Displays text in a smaller font size.
- Commonly used for disclaimers and side comments.

**Example:**
```html
<small>This is small text.</small>
```

### 3.8 Delete Tag (`<del></del>`)
- Represents deleted text.
- Displays a strikethrough line over the text.

**Example:**
```html
<del>Old Price: Rs. 1000</del>
```

### 3.9 Insert Tag (`<ins></ins>`)
- Represents inserted or added text.
- Usually displays an underline.

**Example:**
```html
<ins>Newly added text.</ins>
```

### 3.10 Subscript Tag (`<sub></sub>`)
- Displays text slightly below the normal text line.
- Commonly used in chemical formulas.

**Example:**
```html
H<sub>2</sub>O
```

**Output:** H₂O

### 3.11 Superscript Tag (`<sup></sup>`)
- Displays text slightly above the normal text line.
- Commonly used in mathematical expressions.

**Example:**
```html
10<sup>2</sup>
```

**Output:** 10²

---

## 4. HTML Line Break Tag (`<br>`)

- Used to break a line and move the following content to the next line.
- It is an inline void element.
- It does not require a closing tag.

**Example:**
```html
Hello World!<br>
Welcome to HTML.
```

**Output:**

Hello World!

Welcome to HTML.

---

## 5. HTML Horizontal Rule Tag (`<hr>`)

- Used to create a horizontal line.
- Represents a thematic break between paragraphs or sections.
- It is a block-level void element.
- It does not require a closing tag.

**Example:**
```html
<p>First Section</p>
<hr>
<p>Second Section</p>
```

---

## 6. HTML Anchor Tag (`<a></a>`)

- Used to create hyperlinks in HTML.
- Helps users navigate from one webpage to another.
- Can link to external websites, email addresses, and sections within the same webpage.

**Syntax:**
```html
<a href="https://www.google.com" target="_blank">
    Visit Google
</a>
```

### Important Attributes

#### 1. href
- Stands for Hypertext Reference.
- Specifies the URL or destination of the link.

#### 2. target
- Specifies where the linked page should open.

| Value | Description |
|---|---|
| _self | Opens the link in the same tab (default). |
| _blank | Opens the link in a new tab. |
| _parent | Opens in the parent browsing context. |
| _top | Opens in the full browser window. |

**Example:**
```html
<a href="https://www.instagram.com"
   target="_blank"
   rel="noopener noreferrer">
    Visit Instagram
</a>
```

**Note:** When using `target="_blank"`, adding `rel="noopener noreferrer"` is good practice.

---

## 7. Important HTML Concepts

- HTML tags define the structure and meaning of webpage content.
- HTML attributes provide additional information about elements.
- Block-level elements generally start on a new line.
- Inline elements generally occupy only the required content width.
- Void elements do not require closing tags.
- Semantic tags like `<strong>` and `<em>` provide meaning in addition to visual formatting.

---

# Practical Task - Create Your Self-Introduction Webpage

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
9. Add your social media profile links using the anchor (`<a>`) tag.
10. Make all social media links open in a new tab using `target="_blank"`.

### Social Media Links to Include

- Instagram
- LinkedIn
- GitHub
- Facebook

### Bonus Challenge

- Add your profile picture using the `<img>` tag.
- Add your favorite quote using the `<blockquote>` tag.
- Use subscript and superscript tags somewhere on your webpage.
- Add an email link using `mailto:`.

**Goal:** Practice HTML paragraphs, block-level elements, inline elements, text formatting, attributes, and hyperlinks by building your own introduction webpage.

---

## Day 2 - Quick Revision

| Tag | Purpose |
|---|---|
| `<p>` | Creates a paragraph |
| `<b>` | Makes text bold |
| `<i>` | Makes text italic |
| `<strong>` | Indicates important text |
| `<em>` | Emphasizes text |
| `<u>` | Underlines text |
| `<mark>` | Highlights text |
| `<small>` | Displays smaller text |
| `<del>` | Shows deleted text |
| `<ins>` | Shows inserted text |
| `<sub>` | Creates subscript |
| `<sup>` | Creates superscript |
| `<br>` | Breaks a line |
| `<hr>` | Creates a thematic break |
| `<a>` | Creates hyperlinks |

**End of Day 2 Notes.**