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