# Components

Catalog ID: `https://facets.cloud/a2ui/catalogs/visualise/v1`

FORMAT: Use an array of A2UI 1.0 operations. Put root first in the flat component list, with unique IDs and child IDs as references. Use {"@path":"/value"} for bindings and {"event":{"name":"action"}} for actions.

DESIGN: Use focused layouts, clear labels, and components suited to the data. Provide sources for consequential facts.

Signatures use S for string, N for number, B for boolean, and ? for optional props. See catalog.md for exact schemas.

## Layout: Use for page structure. Prefer Column for vertical content, Grid for repeated cards.
- `Box`(children?:ChildList, onVisible?:Action, role?:S): Use when: A flex container.
- `Column`(children?:ChildList, onVisible?:Action, role?:S): Use when: A vertical flex container.
- `Row`(children?:ChildList, onVisible?:Action, role?:S): Use when: A horizontal flex container.
- `Grid`(children?:ChildList, columns?:N|S, minChildWidth?:N|S, rows?:N|S, onVisible?:Action, role?:S): Use when: A CSS grid container.
- `GridItem`(children?:ChildList, span?:N, rowSpan?:N, onVisible?:Action, role?:S): Use when: A cell of a Grid, with an optional span.
- `Card`(children?:ChildList, child?:ComponentId, variant?:default|outline|section|soft|elevated|transparent, onVisible?:Action, role?:S, shadowStyle?:none|sm|md): Use when: A bordered panel, only for an interactive panel (controls, a form, a configurator); tables, charts and text need none.
- `Spacer`(): Use when: Flexible empty space.
- `Divider`(axis?:horizontal|vertical, spacing?:N|S): Use when: A line between two groups: horizontal, or vertical with axis "vertical" in a Row.
- `Tabs`(tabs:{title:S,child:ComponentId}[], selectedIndex?:N): Use when: Tabs that show one panel at a time. Tabs switch among peer panels; Section groups page content and Card frames an interactive panel.
- `Section`(eyebrow?:S, title:S, description?:S, children:ChildList): Use when: Titled group with eyebrow, title, description, and children.
- `Heading`(text:S, eyebrow?:S, subtitle?:S, level?:1|2|3): Use when: Surface title with optional eyebrow and subtitle.

## Text: Use for prose, labels, and inline content. Prefer Markdown for formatted paragraphs, Text for short copy.
- `Title`(text:S): Use when: A heading for a section or panel.
- `Text`(text?:S|N, children?:ChildList): Use when: Body text; use Markdown for formatted paragraphs.
- `Caption`(text:S|N): Use when: Small secondary text: a hint under a control, or a label in a Row.
- `Label`(text:S|N, htmlFor?:S): Use when: The label of a form field.
- `Bold`(text:S): Use when: Bold inline text.
- `Italic`(text:S): Use when: Italic inline text.
- `Underline`(text:S): Use when: Underlined inline text.
- `Strikethrough`(text:S): Use when: Struck-through inline text.
- `Blockquote`(text:S): Use when: A block quotation with a line on the left.
- `Code`(text:S, language?:S): Use when: A block of code in a monospace font.
- `Markdown`(text:S, streaming?:B): Use when: GitHub-flavored markdown for formatted prose, lists and links.
- `Math`(value:S, block?:B): Use when: A TeX math formula, typeset with KaTeX.
- `ShimmerText`(text:S): Use when: Text with a moving shimmer.
- `Link`(text:S, href:S, title?:S): Use when: A link.
- `CodeBlock`(code:S, language?:S, filename?:S): Use when: Syntax-colored code with language label and copy button.
- `Quote`(text:S, author?:S, role?:S): Use when: Pull quote with attribution: testimonial, review, reviewer comment.
- `Citation`(index?:N, title?:S, url?:S, label?:S, snippet?:S, source?:S): Use when: An inline source marker ([1]) showing title, snippet and link on hover or click.

## Inputs and choices: Use for input and user choices. Prefer ChoicePicker for several picks, RadioGroup for a short single choice, Select for a longer list.
- `Button`(label?:S, onClick?:Action, checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], text?:S, variant?:default|primary|soft|borderless, block?:B, disabled?:B, loading?:B, submit?:B, icon?:S, uniform?:B, href?:S, copy?:S, child?:ComponentId, children?:ChildList, pill?:B): Use when: Sends its onClick event; with href it opens the URL, with copy it copies the text.
- `Pressable`(children?:ChildList, onClick?:Action, href?:S, disabled?:B, tooltip?:S, ariaPressed?:B, onVisible?:Action, role?:S, hoverBackground?:S, insetBorder?:B): Use when: A layout container that the user can click or press with Enter or Space.
- `Form`(children?:ChildList, onSubmit?:Action, label?:S, role?:S): Use when: A layout container that is a form.
- `TextField`(label?:S, value?:S|N, checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], placeholder?:S, variant?:shortText|longText|number|obscured|email|url|tel, name?:S, required?:B, disabled?:B, invalid?:B, autoSelect?:B, mask?:S, pill?:B): Use when: A text input, single-line unless variant is "longText".
- `TextArea`(label?:S, value?:S, checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], placeholder?:S, rows?:N, maxRows?:N, autoResize?:B, name?:S, required?:B, disabled?:B, invalid?:B): Use when: A multi-line text input.
- `Select`(label?:S, options?:(S|{value:S,label?:S,description?:S})[], value?:S, checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], placeholder?:S, name?:S, required?:B, disabled?:B, clearable?:B, clearLabel?:S, searchable?:B, icon?:S, block?:B, pill?:B): Use when: A dropdown list of options.
- `CheckBox`(label?:S, value?:B, checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], name?:S, disabled?:B, required?:B, shape?:round|square): Use when: A checkbox with a label.
- `Radio`(label?:S, value?:S, disabled?:B, required?:B): Use when: One radio button.
- `RadioGroup`(label?:S, options?:(S|{value:S,label?:S,description?:S})[], value?:S, checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], name?:S, variant?:list|pills|cards, disabled?:B, required?:B): Use when: A group of radio buttons.
- `Slider`(label?:S, value?:N, min?:N, max?:N, checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], step?:N, steps?:N, unit?:S, marks?:{value:N,label?:S}[], sliderStyle?:continuous|discrete, disabled?:B, name?:S): Use when: A range slider for a number between min and max.
- `SegmentedControl`(label?:S, options?:(S|{value:S,label?:S,description?:S})[], value?:S, checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], block?:B, variant?:solid|soft|outline|ghost, disabled?:B, pill?:B): Use when: A row of segments.
- `ChoicePicker`(label?:S, options?:(S|{value:S,label?:S,description?:S})[], value?:S[], checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], variant?:multipleSelection|mutuallyExclusive, displayStyle?:checkbox|chips, filterable?:B, disabled?:B, required?:B): Use when: Options as checkboxes or chips: pick one, or several with variant "multipleSelection". ChoicePicker allows several picks; RadioGroup is a short single choice, SegmentedControl a small inline switch, Select a longer list, and Button performs an action.
- `DateTimeInput`(label?:S, value?:S, checks?:{condition?:B|{valid:B,message?:S,code?:S,severity?:error|warning|info},message?:S}[], enableDate?:B, enableTime?:B, timeStep?:N, min?:S, max?:S, placeholder?:S, disabled?:B, required?:B, clearable?:B, block?:B): Use when: A date picker, a time picker with enableTime, or both.
- `FollowUp`(items?:(S|{label:S,message?:S})[], onFollowUp?:Action, title?:S): Use when: Suggested next prompts as pills; a click sends the pill's message as the user's next turn, no event needed.
- `Modal`(trigger?:ComponentId, content?:ComponentId, title?:S, open?:B): Use when: A dialog over the page.
- `Popover`(children?:ChildList, open?:B, showOnHover?:B, hoverOpenDelay?:N): Use when: A small overlay: exactly two children, one PopoverTrigger then one PopoverContent.
- `PopoverTrigger`(children?:ChildList, block?:B): Use when: The trigger of a Popover.
- `PopoverContent`(children?:ChildList, side?:top|bottom|left|right, sideOffset?:N): Use when: The body of a Popover.

## Numbers and status: Use for metrics, status, and completion. Prefer Stat for one KPI, StatGroup for several; Table for service fields, KeyValueList for named facts.
- `Badge`(label:S, variant?:soft|solid|outline, pill?:B): Use when: A small status pill.
- `PulseIndicator`(label?:S, pulseColor?:S, duration?:N, endScale?:N, startOpacity?:N): Use when: A small dot that pulses, for example next to the text "Live".
- `FlashcardFlip`(front?:S, back?:S, hint?:S): Use when: A card that shows the front text.
- `Stat`(label:S, value:S|N, delta?:S, trend?:up|down|flat, caption?:S, tone?:default|positive|negative|warning|info|accent, icon?:S): Use when: One numeric KPI: label, short value (number or <10 chars like '$84k'), optional delta (e.g. Stat is one numeric KPI; StatGroup collects KPIs. Gauge shows a value in a range, RadialProgress shows percent complete, and Progress shows goal or budget completion. KeyValueList is for named facts.
- `StatGroup`(items:{label:S,value:S|N,delta?:S,trend?:up|down|flat}[]): Use when: Compact strip of several KPIs in one card.
- `Progress`(label?:S, value:N, caption?:S, tone?:default|positive|negative|warning|info|accent): Use when: Labelled progress bar, value 0-100: goals, budgets used, completion, coverage.
- `RadialProgress`(label?:S, value:N, display?:S, tone?:default|positive|negative|warning|info|accent): Use when: Ring with centered value, value 0-100: a single score or percent complete.
- `Gauge`(title?:S, value:N, min?:N, max?:N, label?:S, format?:number|currency|percent|compact): Use when: Half-ring gauge for a single value within min..max (score, utilization).
- `TagList`(tags:S[], tone?:default|positive|negative|warning|info|accent): Use when: Wrapping list of tags/chips.
- `Sparkline`(label?:S, values:N[], value?:S, delta?:S, tone?:positive|negative|default): Use when: Tiny trend with label and latest value; a compact KPI with history, fits in a Grid instead of Stat.

## Comparisons and tables: Use for related entities and options side by side. Prefer Table for entities, DataTable for sorting/filtering, ComparisonTable for options.
- `Table`(columns?:(S|{label:S,align?:start|center|end,width?:N|S,componentId?:S}|{componentId:S}|{id:S})[], rows?:?[][], children?:ChildList, caption?:S, columnSizing?:auto|equal, dividers?:B, stickyHeader?:B, emptyLabel?:S, cellComponents?:ChildList): Use when: A data table, in a plain Column, not a Card. Multiple services with per-service health fields fit here. DataTable adds sorting/filtering; ComparisonTable compares options by criteria; KeyValueList shows one entity’s named facts.
- `TableSection`(children?:ChildList, header?:B, rowDivider?:B): Use when: A group of TableRow children in a Table.
- `TableRow`(children?:ChildList, label?:S, header?:B, labelColSpan?:N): Use when: A row of a Table.
- `TableCell`(text?:S|N, children?:ChildList, header?:B, vAlign?:start|center|end, colSpan?:N, rowSpan?:N): Use when: A cell of a TableRow.
- `List`(items?:(S|{label:S,description?:S,icon?:S,value?:S|N})[], children?:ChildList, action?:Action, marker?:bullet|number|rich|none, connector?:none|solid, start?:N, maxMarkerSize?:N): Use when: A list in a Card or next to another component; a plain list of text is markdown. List is a collection; ListItem defines a row, EntityCard presents one entity, and LinkCard previews a URL.
- `ListItem`(label?:S, value?:S|N, action?:Action, children?:ChildList, description?:S, icon?:S, marker?:S, markerSize?:N, disabled?:B): Use when: An item of a List, with a label, a value on the right, a description, an icon and children.
- `DataTable`(title?:S, columns:{key:S,label:S,format?:text|number|currency|percent|badge|date,align?:left|right,color?:danger|warning|info|success|secondary,tone?:danger|warning|info|success|secondary}[], rows:object[], searchable?:B, pageSize?:N): Use when: Sortable, filterable table (TanStack Table).
- `KeyValueList`(title?:S, items:{label:S,value:S|N,hint?:S}[], columns?:N): Use when: Label/value rows, e.g.
- `ComparisonTable`(title?:S, options:S[], rows:{feature:S,values:(S|N|B)[]}[]): Use when: Feature matrix comparing options side by side.
- `EntityCard`(title:S, actions?:{label:S,href?:S,variant?:solid|soft|outline|ghost}[], onAction?:Action, onClick?:Action, subtitle?:S, description?:S, image?:S, imageAspectRatio?:S, meta?:S, badge?:{label:S,color?:secondary|success|danger|warning|info|discovery}, rating?:N, ratingCount?:N, href?:S, layout?:vertical|horizontal): Use when: A card for one product, place, person or listing: image, title, subtitle, description, a price or meta line, badge, rating and up to three buttons.
- `LinkCard`(href:S, title:S, onClick?:Action, description?:S, image?:S, domain?:S, favicon?:B): Use when: A preview of a URL: favicon and domain, title, description, thumbnail.

## Charts: Use for numeric patterns and distributions. Prefer BarChart for categories, LineChart or AreaChart for trends, PieChart for shares.
- `Chart`(data?:object[], xKey?:S, series?:(S|{key:S,label?:S,color?:S})[], chartType?:bar|line|area|scatter|pie|donut, stacked?:B, layout?:vertical|horizontal, yAxis?:{label?:S,min?:N,max?:N,width?:N}, showDots?:B, barRadius?:N, innerRadius?:N|S, outerRadius?:N|S, startAngle?:N, endAngle?:N, cornerRadius?:N, paddingAngle?:N, showLabelLines?:B, showLegend?:B, showGrid?:B, showTooltip?:B, showValueLabels?:B, format?:number|currency|percent, currency?:S, title?:S): Use when: A bar, line, area, scatter, pie or donut chart. Use Chart for a dynamic chart type; BarChart compares categories, LineChart or AreaChart shows trends, PieChart shows shares, Sparkline fits a KPI, and Heatmap shows a value matrix.
- `LineChart`(title?:S, subtitle?:S, format?:number|currency|percent|compact, unit?:S, data:{x:S|N,y:N,series?:S}[], curve?:B): Use when: Trend over ordered x.
- `AreaChart`(title?:S, subtitle?:S, format?:number|currency|percent|compact, unit?:S, data:{x:S|N,y:N,series?:S}[], stacked?:B): Use when: Filled trend for volumes or cumulative totals (traffic, signups); series stack.
- `BarChart`(title?:S, subtitle?:S, format?:number|currency|percent|compact, unit?:S, data:{x:S|N,y:N,series?:S}[], stacked?:B, horizontal?:B): Use when: Compare categories.
- `PieChart`(title?:S, subtitle?:S, format?:number|currency|percent|compact, unit?:S, data:{label:S,value:N}[], donut?:B, centerLabel?:S): Use when: Part-to-whole.
- `Heatmap`(title?:S, subtitle?:S, format?:number|currency|percent|compact, unit?:S, data:{x:S,y:S,value:N}[]): Use when: Matrix of values, e.g.

## Time and progress: Use for ordered events, schedules, and steps. Prefer Timeline for event details, Progress for percent complete.
- `Timeline`(items:{title:S,time?:S,description?:S,status?:done|current|upcoming,icon?:S}[]): Use when: Vertical timeline of dated events or steps with status. Timeline shows dated events or ordered steps; IopStepper is internal: avoid on general pages.

## Diagrams and media: Use for relationships, geography, and visual material. Prefer Diagram (Mermaid) for flows, sequences, states and architecture; Svg only for custom drawings; Map for geography.
- `Diagram`(title?:S, source:S, caption?:S): Use when: Mermaid diagram: flows, sequences, states, architecture, timelines.
- `Flow`(children?:ChildList, columns?:N, rows?:N, layout?:pack|fixed, onVisible?:Action, role?:S): Use when: A masonry-like grid that packs cells of different sizes. Flow with FlowItem shows responsive relationships; Svg draws a fixed diagram and Map shows geography.
- `FlowItem`(children?:ChildList, span?:N, rowSpan?:N, aspectMode?:soft|fixed, onVisible?:Action, role?:S): Use when: A cell of a Flow, with an optional span.
- `Carousel`(children?:ChildList, activeIndex?:N, label?:S, visibleItems?:N, showArrows?:B, previousLabel?:S, nextLabel?:S, snap?:none|proximity|mandatory, snapAlign?:start|center|end, onVisible?:Action, role?:S): Use when: A horizontally scrolling row that snaps to its CarouselItem or CarouselMediaItem children, with arrows.
- `CarouselItem`(children?:ChildList, onVisible?:Action, role?:S): Use when: A slide of a Carousel.
- `CarouselMediaItem`(url:S, children?:ChildList, onClick?:Action, description?:S, href?:S, lightbox?:B, onVisible?:Action, role?:S): Use when: A Carousel slide: an image with its children (a Caption, a Text) under it.
- `Map`(markers?:{label:S,lat:N,lng:N,category?:S,icon?:S}[], selected?:S, route?:B, zoom?:N, center?:{lat:N,lng:N}): Use when: A map with markers; with "route" a line connects them in order.
- `Image`(url:S, description?:S, onOverlayClick?:Action, variant?:icon|avatar|smallFeature|mediumFeature|largeFeature|header, fit?:cover|contain|fill|none|scaleDown, frame?:B, position?:S, hideOnFailure?:B, fallback?:S, hoverZoom?:B, lightbox?:B, actionOverlay?:{label:S,icon?:S,href?:S}): Use when: An image from a URL.
- `Icon`(name:S|{svgPath:S}, label?:S, strokeWeight?:normal|medium|semibold|bold): Use when: A Lucide icon by kebab-case name (for example "arrow-right"), or an A2UI icon name (for example "arrowBack").
- `Favicon`(url:S, alt?:S, frame?:B): Use when: The favicon of the site at a URL.
- `Svg`(paths?:{d:S,fill?:S,stroke?:S,strokeWidth?:N}[], viewBox?:S, label?:S, fill?:S, stroke?:S, strokeWidth?:N, strokeLinecap?:butt|round|square, strokeLinejoin?:miter|round|bevel, preserveAspectRatio?:S, circles?:{cx:N,cy:N,r:N,fill?:S,stroke?:S}[], rects?:{x:N,y:N,width:N,height:N,rx?:N,fill?:S,stroke?:S}[], lines?:{x1:N,y1:N,x2:N,y2:N,stroke?:S}[], texts?:{x:N,y:N,text:S,size?:N,fill?:S,anchor?:start|middle|end}[]): Use when: A vector drawing from primitive shapes (paths, circles, rects, lines, texts).
- `Video`(url:S, title?:S, captions?:{url:S,language?:S,label?:S,kind?:subtitles|captions|descriptions}[], posterUrl?:S): Use when: A video file URL (optional captions) or a YouTube link, privacy-enhanced: the poster shows until play.
- `AudioPlayer`(url:S, description?:S): Use when: An audio player for an audio file URL, with the description above it.
- `HtmlView`(html:S, title?:S): Use when: Raw HTML in a fully sandboxed iframe: no scripts, no same-origin access.
- `ImageGrid`(images?:{url:S,description?:S,caption?:S,href?:S}[], columns?:N, layout?:grid|bento): Use when: A gallery of images in a grid.
- `Tooltip`(trigger?:ComponentId, content?:ComponentId): Use when: Shows `content` when the user points at or focuses `trigger`.

## Feedback: Use for warnings, decisions, and data origins. Prefer Callout for a tip, Alert for a current state, Provenance for data origin.
- `Callout`(title?:S, text:S, icon?:S, actionLabel?:S, onAction?:Action): Use when: Highlighted tip or note with optional emoji/icon and a call to action. Callout highlights a tip or decision; Alert marks a current state and Provenance gives data origin.
- `Alert`(title:S, message?:S, tone?:info|success|warning|error): Use when: Inline alert with icon, title and message.
- `EmptyState`(title:S, description?:S, icon?:S, actionLabel?:S, onAction?:Action): Use when: Empty or zero-results state with icon, title, hint and optional action: no matches, nothing scheduled, inbox zero.
- `A2UIBroken`(text:S): Use when: Inline fallback for an invalid component.
- `A2UIFrame`(): Use when: Pending component frame.
- `Provenance`(kind:source|calculated|observed, text:S): Use when: Origin and method for a data block.

## Agent-specific: Use for internal agent-facing integrations. Prefer general page components; Iop* components are internal: avoid.
- `IopCard`(title?:S, children:ChildList): Use when: the IopCard component. internal: avoid on general pages.
- `IopPill`(text:S, tone?:S): Use when: the IopPill component. internal: avoid on general pages.
- `IopStepper`(steps:S[], current:N): Use when: the IopStepper component. internal: avoid on general pages.
- `IopChoice`(label?:S, options:{label:S,value:S}[], value?:S): Use when: the IopChoice component. internal: avoid on general pages.
- `IopTable`(columns:S[], rows:object[], pills?:S[], bars?:S[], filterColumn?:S, filterValue?:S, maxRows?:N): Use when: the IopTable component. internal: avoid on general pages.
