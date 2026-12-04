# A2UI component catalog

Catalog ID: `https://facets.cloud/a2ui/catalogs/visualise/v1`

Generated from catalog.json. Props are JSON Schema; references name shared A2UI types.

## Box

A flex container. It stacks its children in a column (direction "row" puts them in a row). Use it to group children with gap, padding, border, radius or background.

**Props**

- `component`: `{"const":"Box"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `direction`: `{"description":"Default \"col\"","anyOf":[{"type":"string","enum":["col","row"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Box"}` (add the props needed for your content).

## Column

A vertical flex container. Its default gap already separates sections, so do not add padding, background or a Spacer for space.

**Props**

- `component`: `{"const":"Column"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Column"}` (add the props needed for your content).

## Row

A horizontal flex container. Label and value pair: justify "spaceBetween", a Caption left and a Text with fontWeight "medium" right. Buttons go in a Row at the bottom of a Card: one variant "primary", the others default or "borderless".

**Props**

- `component`: `{"const":"Row"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Row"}` (add the props needed for your content).

## Grid

A CSS grid container. On a narrow screen, its columns collapse towards one column.

**Props**

- `component`: `{"const":"Grid"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `columns`: `{"description":"Column count or CSS template. Default 2","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minChildWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rows`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Grid"}` (add the props needed for your content).

## GridItem

A cell of a Grid, with an optional span. A span that covers all rendered columns fills the row.

**Props**

- `component`: `{"const":"GridItem"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `span`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowSpan`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"GridItem"}` (add the props needed for your content).

## Card

A bordered panel, only for an interactive panel (controls, a form, a configurator); tables, charts and text need none. Give it a Title and a Caption. Separate groups with a Divider or the gap, never a nested Card or bordered Box. Variant "section": no box; "outline": always a box. In markdown mode, without controls it renders as "section" unless variant or border is set.

**Props**

- `component`: `{"const":"Card"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `child`: `{"$ref":"common_types.json#/$defs/ComponentId"}`
- `variant`: `{"anyOf":[{"type":"string","enum":["default","outline","section","soft","elevated","transparent"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadowStyle`: `{"description":"Overrides the shadow of the variant","anyOf":[{"type":"string","enum":["none","sm","md"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"The padding preset: 8, 16 or 24px. Default \"md\"","anyOf":[{"type":"string","enum":["sm","md","lg"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Card"}` (add the props needed for your content).

## Flow

A masonry-like grid that packs cells of different sizes. Put FlowItem children in it.

**Props**

- `component`: `{"const":"Flow"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `columns`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rows`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `layout`: `{"description":"Default \"pack\"","anyOf":[{"type":"string","enum":["pack","fixed"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Flow"}` (add the props needed for your content).

## FlowItem

A cell of a Flow, with an optional span.

**Props**

- `component`: `{"const":"FlowItem"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `span`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowSpan`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectMode`: `{"anyOf":[{"type":"string","enum":["soft","fixed"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"description":"Default \"1 / 1\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"FlowItem"}` (add the props needed for your content).

## Carousel

A horizontally scrolling row that snaps to its CarouselItem or CarouselMediaItem children, with arrows. Bind activeIndex to read or set the slide in view.

**Props**

- `component`: `{"const":"Carousel"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `activeIndex`: `{"description":"The index of the slide in view. Bind it with { \"@path\": \"/x\" } to read or set it","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `label`: `{"description":"A short name of the carousel for screen readers","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `visibleItems`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `showArrows`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `previousLabel`: `{"description":"Default \"Previous\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `nextLabel`: `{"description":"Default \"Next\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `snap`: `{"anyOf":[{"type":"string","enum":["none","proximity","mandatory"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `snapAlign`: `{"anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Carousel"}` (add the props needed for your content).

## CarouselItem

A slide of a Carousel.

**Props**

- `component`: `{"const":"CarouselItem"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"CarouselItem"}` (add the props needed for your content).

## CarouselMediaItem

A Carousel slide: an image with its children (a Caption, a Text) under it. size "sm" 160px, "md" 240px (default), "lg" 320px wide. A click opens all slides full-screen, unless href or onClick is set.

**Props**

- `component`: `{"const":"CarouselMediaItem"}`
- `url`: `{"description":"Image URL","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `onClick`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent when the user clicks the image. It replaces the full-screen view."}`
- `description`: `{"description":"What the image shows, for screen readers","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `href`: `{"description":"Opens this URL in a new tab","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `lightbox`: `{"description":"Default true: a click opens all slides full-screen","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"description":"Default \"4 / 3\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"The width: \"sm\" 160px, \"md\" 240px, \"lg\" 320px. Default \"md\"","anyOf":[{"type":"string","enum":["sm","md","lg"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"CarouselMediaItem"}` (add the props needed for your content).

## Spacer

Flexible empty space. You almost never need it: use the default gap.

**Props**

- `component`: `{"const":"Spacer"}`
- `minSize`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Spacer"}` (add the props needed for your content).

## Divider

A line between two groups: horizontal, or vertical with axis "vertical" in a Row.

**Props**

- `component`: `{"const":"Divider"}`
- `axis`: `{"description":"Default \"horizontal\"","anyOf":[{"type":"string","enum":["horizontal","vertical"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `spacing`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `color`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Divider"}` (add the props needed for your content).

## Tabs

Tabs that show one panel at a time. Each tab has a title and the id of its panel component: "tabs":[{"title":"Specs","child":"specs"}].

**Props**

- `component`: `{"const":"Tabs"}`
- `tabs`: `{"description":"One entry per tab","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"title":{"description":"The tab title","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"child":{"$ref":"common_types.json#/$defs/ComponentId","description":"The id of the panel component"}},"required":["title","child"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `selectedIndex`: `{"description":"The open tab. Default 0. Bind it with { \"@path\": \"/x\" } to read it","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Tabs"}` (add the props needed for your content).

## Title

A heading for a section or panel

**Props**

- `component`: `{"const":"Title"}`
- `text`: `{"description":"Heading text","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `color`: `{"description":"One of default|prose|primary|emphasis|secondary|tertiary|success|info|warning|caution|danger|discovery or a CSS color","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fontWeight`: `{"anyOf":[{"type":"string","enum":["normal","medium","semibold","bold"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `textAlign`: `{"anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `italic`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `truncate`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxLines`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tabularNums`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"md\"","anyOf":[{"type":"string","enum":["sm","md","lg","xl","2xl","3xl","4xl","5xl"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `strong`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Title"}` (add the props needed for your content).

## Text

Body text; use Markdown for formatted paragraphs

**Props**

- `component`: `{"const":"Text"}`
- `text`: `{"description":"Text with inline markdown. A bound number shows as text","anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `color`: `{"description":"One of default|prose|primary|emphasis|secondary|tertiary|success|info|warning|caution|danger|discovery or a CSS color","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fontWeight`: `{"anyOf":[{"type":"string","enum":["normal","medium","semibold","bold"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `textAlign`: `{"anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `italic`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `truncate`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxLines`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tabularNums`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"md\"","anyOf":[{"type":"string","enum":["3xs","2xs","xs","sm","md","lg"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fontSize`: `{"description":"Pixels when a number. Wins over size","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `lineHeight`: `{"description":"A unitless ratio, or CSS","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minLines`: `{"description":"Reserves the height of this many lines","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `strong`: `{"description":"Default false","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `underline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `lineThrough`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `preserveWhitespace`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `highlight`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["green","orange","pink"]},{"type":"boolean"}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Text"}` (add the props needed for your content).

## Caption

Small secondary text: a hint under a control, or a label in a Row. `text` can have inline markdown.

**Props**

- `component`: `{"const":"Caption"}`
- `text`: `{"description":"Caption text","anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `color`: `{"description":"One of default|prose|primary|emphasis|secondary|tertiary|success|info|warning|caution|danger|discovery or a CSS color","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"lg\"","anyOf":[{"type":"string","enum":["sm","md","lg"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fontWeight`: `{"description":"Default \"normal\"","anyOf":[{"type":"string","enum":["normal","medium","semibold","bold"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `textAlign`: `{"anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `truncate`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxLines`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Caption"}` (add the props needed for your content).

## Label

The label of a form field.

**Props**

- `component`: `{"const":"Label"}`
- `text`: `{"description":"Label text","anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `htmlFor`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `color`: `{"description":"One of default|prose|primary|emphasis|secondary|tertiary|success|info|warning|caution|danger|discovery or a CSS color","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"sm\"","anyOf":[{"type":"string","enum":["3xs","2xs","xs","sm","md","lg"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fontWeight`: `{"description":"Default \"medium\"","anyOf":[{"type":"string","enum":["normal","medium","semibold","bold"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `textAlign`: `{"anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `truncate`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Label"}` (add the props needed for your content).

## Bold

Bold inline text.

**Props**

- `component`: `{"const":"Bold"}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fontWeight`: `{"anyOf":[{"type":"string","enum":["normal","medium","semibold","bold"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Bold"}` (add the props needed for your content).

## Italic

Italic inline text.

**Props**

- `component`: `{"const":"Italic"}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Italic"}` (add the props needed for your content).

## Underline

Underlined inline text.

**Props**

- `component`: `{"const":"Underline"}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Underline"}` (add the props needed for your content).

## Strikethrough

Struck-through inline text.

**Props**

- `component`: `{"const":"Strikethrough"}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Strikethrough"}` (add the props needed for your content).

## Badge

A small status pill. Use the colors success, danger and warning only to show a status, not for decoration.

**Props**

- `component`: `{"const":"Badge"}`
- `label`: `{"description":"Badge text","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `variant`: `{"description":"Default \"soft\"","anyOf":[{"type":"string","enum":["soft","solid","outline"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `color`: `{"description":"Default \"secondary\"","anyOf":[{"type":"string","enum":["secondary","success","danger","warning","info","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"md\"","anyOf":[{"type":"string","enum":["sm","md","lg"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `pill`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fontWeight`: `{"description":"Default \"medium\"","anyOf":[{"type":"string","enum":["normal","medium","semibold","bold"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Badge"}` (add the props needed for your content).

## Blockquote

A block quotation with a line on the left. `text` can have inline markdown.

**Props**

- `component`: `{"const":"Blockquote"}`
- `text`: `{"description":"The quoted text, with inline markdown","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Blockquote"}` (add the props needed for your content).

## Code

A block of code in a monospace font.

**Props**

- `component`: `{"const":"Code"}`
- `text`: `{"description":"Source code","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `language`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Code"}` (add the props needed for your content).

## Markdown

GitHub-flavored markdown for formatted prose, lists and links

**Props**

- `component`: `{"const":"Markdown"}`
- `text`: `{"description":"Markdown source","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `streaming`: `{"description":"Default false","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Markdown"}` (add the props needed for your content).

## Math

A TeX math formula, typeset with KaTeX. Set block to true for a centered formula on its own line.

**Props**

- `component`: `{"const":"Math"}`
- `value`: `{"description":"TeX source","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `block`: `{"description":"Default false","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Math"}` (add the props needed for your content).

## ShimmerText

Text with a moving shimmer. It shows that something is loading or pending.

**Props**

- `component`: `{"const":"ShimmerText"}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `color`: `{"description":"One of default|prose|primary|emphasis|secondary|tertiary|success|info|warning|caution|danger|discovery or a CSS color","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fontWeight`: `{"anyOf":[{"type":"string","enum":["normal","medium","semibold","bold"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `textAlign`: `{"anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `italic`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `truncate`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxLines`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tabularNums`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"md\"","anyOf":[{"type":"string","enum":["3xs","2xs","xs","sm","md","lg"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `lineThrough`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"ShimmerText"}` (add the props needed for your content).

## Link

A link. Only http, https and mailto URLs work. It opens in a new tab.

**Props**

- `component`: `{"const":"Link"}`
- `text`: `{"description":"Link text","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `href`: `{"description":"URL","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Link"}` (add the props needed for your content).

## Tooltip

Shows `content` when the user points at or focuses `trigger`. `trigger`: one child id, a Text, Icon or Badge (not a Button or Link). `content`: one child id of short text, no links or buttons.

**Props**

- `component`: `{"const":"Tooltip"}`
- `trigger`: `{"$ref":"common_types.json#/$defs/ComponentId"}`
- `content`: `{"$ref":"common_types.json#/$defs/ComponentId"}`

Example component shape: `{"id":"example","component":"Tooltip"}` (add the props needed for your content).

## Button

Sends its onClick event; with href it opens the URL, with copy it copies the text. Variant "primary" for the one main Button in a Row. submit true submits the Form around it. Its children render instead of the label. With checks it is disabled while a check fails.

**Props**

- `component`: `{"const":"Button"}`
- `label`: `{"description":"The button text","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onClick`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent when the user clicks the button."}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `text`: `{"description":"Same as label. Used when label is not set","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `variant`: `{"description":"Default \"default\": outlined. \"primary\" is filled, for the one main action. \"borderless\" has no box, like a link","anyOf":[{"type":"string","enum":["default","primary","soft","borderless"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `block`: `{"description":"Full width","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `loading`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `submit`: `{"description":"Submits the Form around it. The Form sends its onSubmit event","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `icon`: `{"description":"Lucide icon name","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `uniform`: `{"description":"A square button, for an icon","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `href`: `{"description":"Opens this URL in a new tab on click, instead of onClick","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `copy`: `{"description":"Copies this text to the clipboard on click and shows a check mark, instead of onClick","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `child`: `{"$ref":"common_types.json#/$defs/ComponentId"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `color`: `{"description":"Default \"primary\"","anyOf":[{"type":"string","enum":["primary","secondary","danger"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"lg\"","anyOf":[{"type":"string","enum":["sm","md","lg"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `pill`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Button"}` (add the props needed for your content).

## Pressable

A layout container that the user can click or press with Enter or Space. It sends its onClick event, or opens href. A control inside it sends only its own event.

**Props**

- `component`: `{"const":"Pressable"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `onClick`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent when the user clicks or presses the container."}`
- `href`: `{"description":"Opens this URL in a new tab on click, instead of onClick","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tooltip`: `{"description":"Shown on hover","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `ariaPressed`: `{"description":"For a toggle","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onVisible`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent once, the first time the container scrolls into view. Use it to load more content lazily."}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `hoverBackground`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `insetBorder`: `{"description":"A 1px border inside the box","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Pressable"}` (add the props needed for your content).

## Form

A layout container that is a form. It sends onSubmit when the user submits (a Button with submit true, or Enter in a field). Put its field values in the event context with { "@path": "/x" }.

**Props**

- `component`: `{"const":"Form"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `onSubmit`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent when the user submits the form."}`
- `label`: `{"description":"A short name of the form for screen readers","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","baseline","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `justify`: `{"anyOf":[{"type":"string","enum":["start","center","end","spaceBetween","spaceAround","spaceEvenly","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `wrap`: `{"anyOf":[{"type":"string","enum":["nowrap","wrap","wrap-reverse"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnGap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"description":"Leave it unset. A surface token such as surface, surface-secondary, info, success, warning, danger, discovery, or one with -solid, or a CSS color. Only one summary panel in a Card uses \"surface-secondary\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `border`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `borderColor`: `{"anyOf":[{"type":"string","enum":["default","subtle","strong","info","warning","caution","success","danger","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flex`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `scrollable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clip`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shadow`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"description":"ARIA role","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `flush`: `{"description":"No padding","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minSize`: `{"description":"Minimum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxSize`: `{"description":"Maximum width and height","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disableAutoSpacing`: `{"description":"No default gap between children","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Form"}` (add the props needed for your content).

## TextField

A text input, single-line unless variant is "longText". Bind value with { "@path": "/x" } to read what the user typed. Give it a label.

**Props**

- `component`: `{"const":"TextField"}`
- `label`: `{"description":"The visible label of the field. Always set it","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"Bind it with { \"@path\": \"/x\" } to read what the user typed","anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `placeholder`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `variant`: `{"description":"Default \"shortText\". \"longText\" is a multi-line field, \"obscured\" a password","anyOf":[{"type":"string","enum":["shortText","longText","number","obscured","email","url","tel"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `name`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `required`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `invalid`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `autoSelect`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `mask`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"xl\"","anyOf":[{"type":"string","enum":["sm","md","lg","xl"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `pill`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"TextField"}` (add the props needed for your content).

## TextArea

A multi-line text input. Bind value with { "@path": "/x" } to read what the user typed. Give it a label.

**Props**

- `component`: `{"const":"TextArea"}`
- `label`: `{"description":"The visible label of the field. Always set it","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"Bind it with { \"@path\": \"/x\" } to read what the user entered","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `placeholder`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rows`: `{"description":"Default 3","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxRows`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `autoResize`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `name`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `required`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `invalid`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"xl\"","anyOf":[{"type":"string","enum":["sm","md","lg","xl"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"TextArea"}` (add the props needed for your content).

## Select

A dropdown list of options. Bind value with { "@path": "/x" } to read the chosen option. Give it a label.

**Props**

- `component`: `{"const":"Select"}`
- `label`: `{"description":"The visible label of the field. Always set it","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `options`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"anyOf":[{"type":"string"},{"type":"object","properties":{"value":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"description":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["value"],"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"Bind it with { \"@path\": \"/x\" } to read what the user entered","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `placeholder`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `name`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `required`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clearable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clearLabel`: `{"description":"The label of the empty option","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `searchable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `icon`: `{"description":"Lucide icon shown before the value","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `block`: `{"description":"Full width","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"xl\"","anyOf":[{"type":"string","enum":["sm","md","lg","xl"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `pill`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Select"}` (add the props needed for your content).

## CheckBox

A checkbox with a label. Bind value with { "@path": "/x" } to read its state, true or false.

**Props**

- `component`: `{"const":"CheckBox"}`
- `label`: `{"description":"The label text. Always set it","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"True when checked. Bind it with { \"@path\": \"/x\" } to read the state of the box","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `name`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `required`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `shape`: `{"description":"Default \"round\"","anyOf":[{"type":"string","enum":["round","square"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `lineThrough`: `{"description":"Default false. Strikes the label when the box is checked","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"CheckBox"}` (add the props needed for your content).

## Radio

One radio button. Use RadioGroup instead, because it keeps the chosen value.

**Props**

- `component`: `{"const":"Radio"}`
- `label`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `required`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Radio"}` (add the props needed for your content).

## RadioGroup

A group of radio buttons. The user chooses one option. Bind value with { "@path": "/x" } to read it. Give it a label.

**Props**

- `component`: `{"const":"RadioGroup"}`
- `label`: `{"description":"The visible label of the field. Always set it","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `options`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"anyOf":[{"type":"string"},{"type":"object","properties":{"value":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"description":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["value"],"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"Bind it with { \"@path\": \"/x\" } to read what the user entered","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `name`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `direction`: `{"description":"Default \"row\"","anyOf":[{"type":"string","enum":["row","col"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `variant`: `{"anyOf":[{"type":"string","enum":["list","pills","cards"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `required`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"RadioGroup"}` (add the props needed for your content).

## Slider

A range slider for a number between min and max. Bind value with { "@path": "/x" } to read the number. Give it a label.

**Props**

- `component`: `{"const":"Slider"}`
- `label`: `{"description":"The visible label of the field. Always set it","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"Bind it with { \"@path\": \"/x\" } to read the number","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `min`: `{"description":"Default 0","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `max`: `{"description":"Default 100","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `step`: `{"description":"Default 1","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `steps`: `{"description":"The number of equal divisions between min and max, instead of step","anyOf":[{"type":"integer","minimum":1},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `unit`: `{"description":"Unit after the value, for example \"%\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `marks`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"value":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["value"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `sliderStyle`: `{"description":"Default \"continuous\"","anyOf":[{"type":"string","enum":["continuous","discrete"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `name`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Slider"}` (add the props needed for your content).

## SegmentedControl

A row of segments. The user chooses one option. Use it for 2 to 5 short options. Bind value with { "@path": "/x" } to read it.

**Props**

- `component`: `{"const":"SegmentedControl"}`
- `label`: `{"description":"The visible label of the field. Always set it","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `options`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"anyOf":[{"type":"string"},{"type":"object","properties":{"value":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"description":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["value"],"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"Bind it with { \"@path\": \"/x\" } to read what the user entered","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `block`: `{"description":"Full width","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `variant`: `{"description":"Default \"ghost\"","anyOf":[{"type":"string","enum":["solid","soft","outline","ghost"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"lg\"","anyOf":[{"type":"string","enum":["sm","md","lg","xl"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `pill`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"SegmentedControl"}` (add the props needed for your content).

## ChoicePicker

Options as checkboxes or chips: pick one, or several with variant "multipleSelection". Its value is the list of chosen values. Give it a label.

**Props**

- `component`: `{"const":"ChoicePicker"}`
- `label`: `{"description":"The visible label of the field. Always set it","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `options`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"anyOf":[{"type":"string"},{"type":"object","properties":{"value":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"description":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["value"],"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"The chosen option values. Bind it with { \"@path\": \"/x\" } to a string list","anyOf":[{"type":"array","items":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `variant`: `{"description":"Default \"mutuallyExclusive\": the user picks one option","anyOf":[{"type":"string","enum":["multipleSelection","mutuallyExclusive"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `displayStyle`: `{"description":"Default \"checkbox\". \"chips\" shows the options as pills","anyOf":[{"type":"string","enum":["checkbox","chips"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `filterable`: `{"description":"Default false. Shows a field that filters the options","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `required`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"ChoicePicker"}` (add the props needed for your content).

## DateTimeInput

A date picker, a time picker with enableTime, or both. timeStep (minutes) offers fixed times, e.g. 30 for a booking. The value is ISO 8601. Give it a label.

**Props**

- `component`: `{"const":"DateTimeInput"}`
- `label`: `{"description":"The visible label of the field. Always set it","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"ISO 8601: \"YYYY-MM-DD\", \"HH:MM\" or \"YYYY-MM-DDTHH:MM\". Bind it with { \"@path\": \"/x\" }","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `checks`: `{"description":"Validation rules. The control shows the first failed one","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"condition":{"description":"A validator call, for example {\"@call\":\"required\",\"args\":{\"value\":{\"@path\":\"/x\"}}}, or a boolean binding","anyOf":[{"anyOf":[{"type":"boolean"},{"type":"object","properties":{"valid":{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"code":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"severity":{"anyOf":[{"type":"string","enum":["error","warning","info"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["valid"],"additionalProperties":true}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"Shown when the check fails, instead of the default message","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `enableDate`: `{"description":"The user picks a date. Default true unless only enableTime is set","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `enableTime`: `{"description":"The user picks a time","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `timeStep`: `{"description":"Minutes between the times the user can pick, e.g. 15 or 30. Shows the time as a list","anyOf":[{"type":"integer","minimum":1,"maximum":720},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `min`: `{"description":"The earliest value, ISO 8601","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `max`: `{"description":"The latest value, ISO 8601","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `placeholder`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `required`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `clearable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `block`: `{"description":"Full width","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"DateTimeInput"}` (add the props needed for your content).

## PulseIndicator

A small dot that pulses, for example next to the text "Live". Set label when no text next to the dot says what it means.

**Props**

- `component`: `{"const":"PulseIndicator"}`
- `label`: `{"description":"What the dot means, for screen readers. Leave it unset when text next to the dot says the same","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `pulseColor`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `duration`: `{"description":"Milliseconds. Default 1500","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `endScale`: `{"description":"Default 2.4","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `startOpacity`: `{"description":"Default 0.6","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `color`: `{"description":"Text color token. Default \"success\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Pixels. Default 12","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"PulseIndicator"}` (add the props needed for your content).

## FlashcardFlip

A card that shows the front text. A click or the Enter key flips it to the back text, and again to the front.

**Props**

- `component`: `{"const":"FlashcardFlip"}`
- `front`: `{"description":"The text on the front","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `back`: `{"description":"The text on the back","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `hint`: `{"description":"A small line under the front, for example \"Click to flip\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"FlashcardFlip"}` (add the props needed for your content).

## Popover

A small overlay: exactly two children, one PopoverTrigger then one PopoverContent. A click on the trigger toggles it; Escape or a click outside closes it.

**Props**

- `component`: `{"const":"Popover"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `open`: `{"description":"Default false","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `showOnHover`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `hoverOpenDelay`: `{"description":"Milliseconds before a hover opens it. Default 0","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Popover"}` (add the props needed for your content).

## PopoverTrigger

The trigger of a Popover. Its children are the label of the trigger: a Text or an Icon. Do not put a Button in it, because the trigger is already a button.

**Props**

- `component`: `{"const":"PopoverTrigger"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `block`: `{"description":"Full width","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"PopoverTrigger"}` (add the props needed for your content).

## PopoverContent

The body of a Popover. It shows only when the Popover is open.

**Props**

- `component`: `{"const":"PopoverContent"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `side`: `{"description":"Default \"bottom\"","anyOf":[{"type":"string","enum":["top","bottom","left","right"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `sideOffset`: `{"description":"Pixels between the trigger and the content. Default 6","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `align`: `{"description":"Default \"center\"","anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"description":"4px steps when a number","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"PopoverContent"}` (add the props needed for your content).

## Modal

A dialog over the page. A click on the trigger (a Button or a Text) opens the content in the dialog. Escape, the close button or a click on the backdrop closes it.

**Props**

- `component`: `{"const":"Modal"}`
- `trigger`: `{"$ref":"common_types.json#/$defs/ComponentId"}`
- `content`: `{"$ref":"common_types.json#/$defs/ComponentId"}`
- `title`: `{"description":"The heading of the dialog","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `open`: `{"description":"Default false. Bind it with { \"@path\": \"/x\" } to read it","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"description":"Default 480","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Modal"}` (add the props needed for your content).

## Table

A data table, in a plain Column, not a Card. Give "columns" and "rows", or "children": TableSection or TableRow ids, or a template { "componentId", "path" } repeating a TableRow per item. A component in a cell or header (Badge, Button, Icon, Text): { "componentId": "<id>" }, with the id in "cellComponents".

**Props**

- `component`: `{"const":"Table"}`
- `columns`: `{"description":"Default []","anyOf":[{"type":"array","items":{"anyOf":[{"anyOf":[{"type":"string"},{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"align":{"anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"width":{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"componentId":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label"],"additionalProperties":false},{"anyOf":[{"type":"object","properties":{"componentId":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["componentId"],"additionalProperties":false},{"type":"object","properties":{"id":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["id"],"additionalProperties":false}]}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rows`: `{"description":"A list of row lists. A cell is a string, a number, or { \"componentId\": \"<id>\" } to show a component. Default []","anyOf":[{"type":"array","items":{"anyOf":[{"type":"array","items":{"anyOf":[{},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `caption`: `{"description":"A short name of the table for screen readers. It is not shown","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columnSizing`: `{"description":"Default \"auto\"","anyOf":[{"type":"string","enum":["auto","equal"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `dividers`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `stickyHeader`: `{"description":"Default false","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `emptyLabel`: `{"description":"Default \"No rows\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `cellComponents`: `{"$ref":"common_types.json#/$defs/ChildList"}`

Example component shape: `{"id":"example","component":"Table"}` (add the props needed for your content).

## TableSection

A group of TableRow children in a Table. With header true, it is the header of the table.

**Props**

- `component`: `{"const":"TableSection"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `header`: `{"description":"Renders the rows as the header","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowDivider`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"TableSection"}` (add the props needed for your content).

## TableRow

A row of a Table. Its children are TableCell ids, or a template. With label, a header cell with that text starts the row.

**Props**

- `component`: `{"const":"TableRow"}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `label`: `{"description":"The text of a header cell at the start of the row","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `header`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `labelColSpan`: `{"description":"Columns the label cell spans","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"TableRow"}` (add the props needed for your content).

## TableCell

A cell of a TableRow. It shows "text", or its children. With header true, it is a header cell.

**Props**

- `component`: `{"const":"TableCell"}`
- `text`: `{"anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `header`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `vAlign`: `{"description":"Default \"start\"","anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `colSpan`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rowSpan`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `padding`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"TableCell"}` (add the props needed for your content).

## List

A list in a Card or next to another component; a plain list of text is markdown. Give "items": an item with a value and no action is a key-value row (Price: $1,599). Or give "children": ListItem ids or a template. With "action" the user picks an item; the event context gets its index, label and value.

**Props**

- `component`: `{"const":"List"}`
- `items`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"anyOf":[{"type":"string"},{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"description":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"icon":{"description":"Lucide icon name","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"value":{"description":"Without an action: shown on the right of the label, for a key and value fact. With an action: the payload of the pick, not shown","anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label"],"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `action`: `{"$ref":"common_types.json#/$defs/Action","description":"Runs when the user picks an item. The args are the index, label and value of the item."}`
- `direction`: `{"description":"Default \"vertical\". \"horizontal\" scrolls sideways","anyOf":[{"type":"string","enum":["vertical","horizontal"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `marker`: `{"description":"Default \"bullet\"","anyOf":[{"type":"string","enum":["bullet","number","rich","none"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `connector`: `{"description":"Default \"none\"","anyOf":[{"type":"string","enum":["none","solid"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `start`: `{"description":"The first number of marker \"number\"","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxMarkerSize`: `{"description":"The width of the marker column in pixels","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `align`: `{"anyOf":[{"type":"string","enum":["start","center","end","stretch"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"List"}` (add the props needed for your content).

## ListItem

An item of a List, with a label, a value on the right, a description, an icon and children. With an "action", the user can pick it.

**Props**

- `component`: `{"const":"ListItem"}`
- `label`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"description":"Without an action: shown on the right of the label, for a key and value fact","anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `action`: `{"$ref":"common_types.json#/$defs/Action","description":"Runs when the user picks the item."}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`
- `description`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `icon`: `{"description":"Lucide icon name","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `marker`: `{"description":"Shows this text as the marker","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `markerSize`: `{"description":"The width of the marker column in pixels","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `disabled`: `{"description":"Greys the item out and ignores its action","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"ListItem"}` (add the props needed for your content).

## Chart

A bar, line, area, scatter, pie or donut chart. "data" is a list of objects. "xKey" is the field of the category. "series" are the value fields.

**Props**

- `component`: `{"const":"Chart"}`
- `data`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","additionalProperties":{"anyOf":[{},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `xKey`: `{"description":"The field of the category axis","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `series`: `{"description":"Default: every number field except xKey","anyOf":[{"type":"array","items":{"anyOf":[{"anyOf":[{"type":"string"},{"type":"object","properties":{"key":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"color":{"description":"A text color token or a CSS color","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["key"],"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `chartType`: `{"description":"Default \"bar\"","anyOf":[{"type":"string","enum":["bar","line","area","scatter","pie","donut"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `stacked`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `layout`: `{"description":"\"horizontal\" draws the bars from left to right. Default \"vertical\"","anyOf":[{"type":"string","enum":["vertical","horizontal"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `yAxis`: `{"description":"Example: {label: \"Revenue (USD)\", min: 0, max: 100}. In a horizontal chart it is the horizontal axis, and width sets the category axis width","anyOf":[{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"min":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"max":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"width":{"description":"Pixels","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `showDots`: `{"description":"Point markers on a line or area","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `barRadius`: `{"description":"The corner radius of a bar, in pixels","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `innerRadius`: `{"description":"Pie and donut","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `outerRadius`: `{"description":"Pie and donut","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `startAngle`: `{"description":"Pie and donut. Default 90","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `endAngle`: `{"description":"Pie and donut. Default -270","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `cornerRadius`: `{"description":"The corners of a slice","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `paddingAngle`: `{"description":"The gap between slices","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `showLabelLines`: `{"description":"Leader lines of the slice labels. Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `showLegend`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `showGrid`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `showTooltip`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `showValueLabels`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `format`: `{"description":"With \"percent\", data values and axis min/max are fractions: 0.4 shows as 40%; for 0% to 10%, use min: 0 and max: 0.1.","anyOf":[{"type":"string","enum":["number","currency","percent"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `currency`: `{"description":"ISO code. Default \"USD\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"description":"Pixels. Default 240","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Chart"}` (add the props needed for your content).

## Map

A map with markers; with "route" a line connects them in order. Bind "selected" to get the label of the marker the user picks. Without maps it shows a list of the places.

**Props**

- `component`: `{"const":"Map"}`
- `markers`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"lat":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"lng":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"category":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"icon":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label","lat","lng"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `selected`: `{"description":"The label of the selected marker. Bind it with { \"@path\": \"/x\" } to read the choice of the user","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `route`: `{"description":"Draws a line through the markers in order","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `zoom`: `{"description":"With two or more markers, only the highest zoom of the fit","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `center`: `{"anyOf":[{"type":"object","properties":{"lat":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"lng":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["lat","lng"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"description":"Pixels. Default 240","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Map"}` (add the props needed for your content).

## Image

An image from a URL. A click opens it full-screen. Set description to say what the image shows, unless it is only decoration.

**Props**

- `component`: `{"const":"Image"}`
- `url`: `{"description":"Image URL","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `description`: `{"description":"What the image shows, for screen readers. Leave it unset only for a decorative image","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onOverlayClick`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent when the user clicks the actionOverlay button and it has no href."}`
- `variant`: `{"description":"The size: \"icon\" 24px, \"avatar\" 40px round, \"smallFeature\" 160px wide, \"largeFeature\" and \"header\" full width. Default \"mediumFeature\": the natural size","anyOf":[{"type":"string","enum":["icon","avatar","smallFeature","mediumFeature","largeFeature","header"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fit`: `{"description":"CSS object-fit. Default \"cover\"","anyOf":[{"type":"string","enum":["cover","contain","fill","none","scaleDown"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `frame`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `position`: `{"description":"CSS object-position, for example \"top\" or \"50% 20%\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `hideOnFailure`: `{"description":"Default false","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fallback`: `{"description":"Text shown in place of the image when it does not load","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `hoverZoom`: `{"description":"A slight zoom on hover","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `lightbox`: `{"description":"Default true: a click opens the image full-screen","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `actionOverlay`: `{"description":"A button over the bottom-right corner of the image. Without href, it sends onOverlayClick","anyOf":[{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"icon":{"description":"Lucide icon name","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"href":{"description":"Opens this URL in a new tab","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `radius`: `{"anyOf":[{"anyOf":[{"type":"string","enum":["2xs","xs","sm","md","lg","xl","2xl","3xl","4xl","full"]},{"type":"number"},{"type":"string"},{"type":"object","properties":{"topLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"topRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomLeft":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"bottomRight":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minWidth`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `minHeight`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `background`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Image"}` (add the props needed for your content).

## Icon

A Lucide icon by kebab-case name (for example "arrow-right"), or an A2UI icon name (for example "arrowBack"). Set label when no text next to the icon says what it means.

**Props**

- `component`: `{"const":"Icon"}`
- `name`: `{"description":"A Lucide icon name in kebab-case (\"arrow-right\"), an A2UI icon name (\"arrowBack\"), or { \"svgPath\" } on a 24px grid","anyOf":[{"anyOf":[{"type":"string"},{"type":"object","properties":{"svgPath":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["svgPath"],"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `label`: `{"description":"What the icon means, for screen readers. Leave it unset when text next to the icon says the same","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Default \"md\"","anyOf":[{"anyOf":[{"type":"string","enum":["sm","md","lg","xl"]},{"type":"number"}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `color`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"description":"Default false","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `strokeWeight`: `{"description":"The stroke width","anyOf":[{"type":"string","enum":["normal","medium","semibold","bold"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Icon"}` (add the props needed for your content).

## Favicon

The favicon of the site at a URL.

**Props**

- `component`: `{"const":"Favicon"}`
- `url`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `alt`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `frame`: `{"description":"Default false","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"description":"Pixels. Default 16","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `inline`: `{"description":"Default false","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Favicon"}` (add the props needed for your content).

## Svg

A vector drawing from primitive shapes (paths, circles, rects, lines, texts). Colors take text color tokens or CSS colors.

**Props**

- `component`: `{"const":"Svg"}`
- `paths`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"d":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"fill":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"stroke":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"strokeWidth":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["d"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `viewBox`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `label`: `{"description":"What the drawing shows, for screen readers. Leave it unset for a decorative drawing","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `fill`: `{"description":"Default \"currentColor\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `stroke`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `strokeWidth`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `strokeLinecap`: `{"anyOf":[{"type":"string","enum":["butt","round","square"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `strokeLinejoin`: `{"anyOf":[{"type":"string","enum":["miter","round","bevel"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `preserveAspectRatio`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `circles`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"cx":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"cy":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"r":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"fill":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"stroke":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["cx","cy","r"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rects`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"x":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"y":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"width":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"height":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"rx":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"fill":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"stroke":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["x","y","width","height"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `lines`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"x1":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"y1":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"x2":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"y2":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"stroke":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["x1","y1","x2","y2"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `texts`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"x":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"y":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"text":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"size":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"fill":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"anchor":{"anyOf":[{"type":"string","enum":["start","middle","end"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["x","y","text"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `size`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `color`: `{"description":"Default \"prose\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Svg"}` (add the props needed for your content).

## Video

A video file URL (optional captions) or a YouTube link, privacy-enhanced: the poster shows until play. Other video sites show as a link. Set title.

**Props**

- `component`: `{"const":"Video"}`
- `url`: `{"description":"The URL of a video file, or of a YouTube video or short. A page on another video site shows as a link","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `title`: `{"description":"Names the video for screen readers","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `captions`: `{"description":"Caption tracks of a video file","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"url":{"description":"The URL of a WebVTT file","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"language":{"description":"BCP 47, for example \"en\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"label":{"description":"Shown in the captions menu","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"kind":{"anyOf":[{"type":"string","enum":["subtitles","captions","descriptions"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["url"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `posterUrl`: `{"description":"The image shown before the video plays","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"description":"Default \"16 / 9\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"description":"Default \"100%\"","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxWidth`: `{"description":"Default \"100%\"","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Video"}` (add the props needed for your content).

## AudioPlayer

An audio player for an audio file URL, with the description above it.

**Props**

- `component`: `{"const":"AudioPlayer"}`
- `url`: `{"description":"The URL of the audio file","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `description`: `{"description":"A title or summary of the audio, shown above the player","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `weight`: `{"description":"flex-grow in a Row or Column","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"AudioPlayer"}` (add the props needed for your content).

## HtmlView

Raw HTML in a fully sandboxed iframe: no scripts, no same-origin access. Set title to name the content.

**Props**

- `component`: `{"const":"HtmlView"}`
- `html`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"description":"Pixels when a number. Default 360","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"description":"Default \"100%\"","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"HtmlView"}` (add the props needed for your content).

## LinkCard

A preview of a URL: favicon and domain, title, description, thumbnail. A click opens it in a new tab, or sends onClick when bound. For sources, articles and products with a page.

**Props**

- `component`: `{"const":"LinkCard"}`
- `href`: `{"description":"The URL (http, https)","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `title`: `{"description":"The page title","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onClick`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent when the user clicks the card, instead of the link."}`
- `description`: `{"description":"One or two lines","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `image`: `{"description":"A thumbnail URL","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `domain`: `{"description":"Shown next to the favicon. Default: the host of href","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `favicon`: `{"description":"Default true","anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"LinkCard"}` (add the props needed for your content).

## Citation

An inline source marker ([1]) showing title, snippet and link on hover or click. Put it right after the sentence it supports, as a child of a Text or in a Row.

**Props**

- `component`: `{"const":"Citation"}`
- `index`: `{"description":"The marker number. Default 1","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `title`: `{"description":"The source title","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `url`: `{"description":"The source URL (http, https)","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `label`: `{"description":"Marker text instead of the number, for example a domain","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `snippet`: `{"description":"The quoted passage, one or two lines","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `source`: `{"description":"The publisher or domain. Default: the host of url","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Citation"}` (add the props needed for your content).

## FollowUp

Suggested next prompts as pills; a click sends the pill's message as the user's next turn, no event needed. At the end of a surface, two to four short items.

**Props**

- `component`: `{"const":"FollowUp"}`
- `items`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"anyOf":[{"type":"string"},{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"message":{"description":"The text sent when the user clicks. Default: label","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label"],"additionalProperties":false}]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onFollowUp`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent when the user clicks a pill. The args carry the message of the pill."}`
- `title`: `{"description":"A caption above the pills","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"FollowUp"}` (add the props needed for your content).

## EntityCard

A card for one product, place, person or listing: image, title, subtitle, description, a price or meta line, badge, rating and up to three buttons. href opens a page; onClick is sent when bound. Use a Grid of them for several things.

**Props**

- `component`: `{"const":"EntityCard"}`
- `title`: `{"description":"The name","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `actions`: `{"description":"Up to three buttons. A button without href sends onAction with its label","anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"href":{"description":"Opens this URL in a new tab","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"variant":{"anyOf":[{"type":"string","enum":["solid","soft","outline","ghost"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"maxItems":3},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onAction`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent when the user clicks a button without href. The args carry the label of the button."}`
- `onClick`: `{"$ref":"common_types.json#/$defs/Action","description":"Sent when the user clicks the card and it has no href."}`
- `subtitle`: `{"description":"A second line, for example the brand or category","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `description`: `{"description":"Up to three lines","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `image`: `{"description":"An image URL","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `imageAspectRatio`: `{"description":"Default \"4 / 3\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `meta`: `{"description":"A short fact line, for example \"$29 / month\" or \"Open until 22:00\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `badge`: `{"anyOf":[{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"color":{"anyOf":[{"type":"string","enum":["secondary","success","danger","warning","info","discovery"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rating`: `{"description":"0 to 5, shown as stars","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `ratingCount`: `{"description":"The number of ratings","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `href`: `{"description":"Opens this URL in a new tab when the user clicks the card","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `layout`: `{"description":"Default \"vertical\". \"horizontal\" puts the image on the left","anyOf":[{"type":"string","enum":["vertical","horizontal"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `width`: `{"anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"EntityCard"}` (add the props needed for your content).

## ImageGrid

A gallery of images in a grid. A click opens the image full-screen, with arrows to the other images. layout "bento" makes the first image twice as large.

**Props**

- `component`: `{"const":"ImageGrid"}`
- `images`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"url":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"description":{"description":"What the image shows","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"caption":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"href":{"description":"Opens this URL instead of the full-screen view","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["url"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columns`: `{"description":"Default 3","anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `layout`: `{"description":"Default \"grid\". \"bento\" makes the first image twice as large","anyOf":[{"type":"string","enum":["grid","bento"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `aspectRatio`: `{"description":"Default \"1 / 1\"","anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `gap`: `{"description":"Default 2","anyOf":[{"type":["number","string"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"ImageGrid"}` (add the props needed for your content).

## Section

Titled group with eyebrow, title, description, and children.

**Props**

- `component`: `{"const":"Section"}`
- `eyebrow`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `description`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`

Example component shape: `{"id":"example","component":"Section"}` (add the props needed for your content).

## Heading

Surface title with optional eyebrow and subtitle. Start most surfaces with one.

**Props**

- `component`: `{"const":"Heading"}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `eyebrow`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `subtitle`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `level`: `{"anyOf":[{"type":"string","enum":["1","2","3"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Heading"}` (add the props needed for your content).

## Stat

One numeric KPI: label, short value (number or <10 chars like '$84k'), optional delta (e.g. '+4.2%'), caption. Not for sentences.

**Props**

- `component`: `{"const":"Stat"}`
- `label`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `delta`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `trend`: `{"anyOf":[{"type":"string","enum":["up","down","flat"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `caption`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tone`: `{"anyOf":[{"type":"string","enum":["default","positive","negative","warning","info","accent"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `icon`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Stat"}` (add the props needed for your content).

## StatGroup

Compact strip of several KPIs in one card.

**Props**

- `component`: `{"const":"StatGroup"}`
- `items`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"value":{"anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"delta":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"trend":{"anyOf":[{"type":"string","enum":["up","down","flat"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label","value"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"StatGroup"}` (add the props needed for your content).

## DataTable

Sortable, filterable table (TanStack Table). columns [{key,label,format?}], rows are objects keyed by column key.

**Props**

- `component`: `{"const":"DataTable"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columns`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"key":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"format":{"anyOf":[{"type":"string","enum":["text","number","currency","percent","badge","date"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"align":{"anyOf":[{"type":"string","enum":["left","right"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"color":{"anyOf":[{"type":"string","enum":["danger","warning","info","success","secondary"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"tone":{"anyOf":[{"type":"string","enum":["danger","warning","info","success","secondary"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["key","label"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rows`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","additionalProperties":{"anyOf":[{},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `searchable`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `pageSize`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"DataTable"}` (add the props needed for your content).

## KeyValueList

Label/value rows, e.g. specs or order details.

**Props**

- `component`: `{"const":"KeyValueList"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `items`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"value":{"anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"hint":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label","value"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `columns`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"KeyValueList"}` (add the props needed for your content).

## Timeline

Vertical timeline of dated events or steps with status.

**Props**

- `component`: `{"const":"Timeline"}`
- `items`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"title":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"time":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"description":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"status":{"anyOf":[{"type":"string","enum":["done","current","upcoming"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"icon":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["title"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Timeline"}` (add the props needed for your content).

## Progress

Labelled progress bar, value 0-100: goals, budgets used, completion, coverage.

**Props**

- `component`: `{"const":"Progress"}`
- `label`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `caption`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tone`: `{"anyOf":[{"type":"string","enum":["default","positive","negative","warning","info","accent"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Progress"}` (add the props needed for your content).

## RadialProgress

Ring with centered value, value 0-100: a single score or percent complete.

**Props**

- `component`: `{"const":"RadialProgress"}`
- `label`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `display`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tone`: `{"anyOf":[{"type":"string","enum":["default","positive","negative","warning","info","accent"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"RadialProgress"}` (add the props needed for your content).

## Gauge

Half-ring gauge for a single value within min..max (score, utilization).

**Props**

- `component`: `{"const":"Gauge"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `min`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `max`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `label`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `format`: `{"anyOf":[{"type":"string","enum":["number","currency","percent","compact"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Gauge"}` (add the props needed for your content).

## TagList

Wrapping list of tags/chips.

**Props**

- `component`: `{"const":"TagList"}`
- `tags`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tone`: `{"anyOf":[{"type":"string","enum":["default","positive","negative","warning","info","accent"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"TagList"}` (add the props needed for your content).

## ComparisonTable

Feature matrix comparing options side by side. options are the option names as strings; rows [{feature, values}] with one value per option, in the same order, each true/false/text; highlight is the recommended option's index in options (0 is the first).

**Props**

- `component`: `{"const":"ComparisonTable"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `options`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rows`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"feature":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"values":{"anyOf":[{"type":"array","items":{"anyOf":[{"type":["string","number","boolean"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["feature","values"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `highlight`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"ComparisonTable"}` (add the props needed for your content).

## Callout

Highlighted tip or note with optional emoji/icon and a call to action.

**Props**

- `component`: `{"const":"Callout"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `icon`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `actionLabel`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onAction`: `{"$ref":"common_types.json#/$defs/Action","description":"Fires when the call-to-action button is clicked."}`

Example component shape: `{"id":"example","component":"Callout"}` (add the props needed for your content).

## Alert

Inline alert with icon, title and message.

**Props**

- `component`: `{"const":"Alert"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `message`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tone`: `{"anyOf":[{"type":"string","enum":["info","success","warning","error"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Alert"}` (add the props needed for your content).

## EmptyState

Empty or zero-results state with icon, title, hint and optional action: no matches, nothing scheduled, inbox zero.

**Props**

- `component`: `{"const":"EmptyState"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `description`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `icon`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `actionLabel`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `onAction`: `{"$ref":"common_types.json#/$defs/Action","description":"Fires when the action button is clicked."}`

Example component shape: `{"id":"example","component":"EmptyState"}` (add the props needed for your content).

## CodeBlock

Syntax-colored code with language label and copy button. Use for any code, config, command or diff snippet.

**Props**

- `component`: `{"const":"CodeBlock"}`
- `code`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `language`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `filename`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"CodeBlock"}` (add the props needed for your content).

## Quote

Pull quote with attribution: testimonial, review, reviewer comment.

**Props**

- `component`: `{"const":"Quote"}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `author`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `role`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Quote"}` (add the props needed for your content).

## LineChart

Trend over ordered x. data [{x,y,series?}]; one line per series.

**Props**

- `component`: `{"const":"LineChart"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `subtitle`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `format`: `{"anyOf":[{"type":"string","enum":["number","currency","percent","compact"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `unit`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `data`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"x":{"anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"y":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"series":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["x","y"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `curve`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `highlight`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"LineChart"}` (add the props needed for your content).

## AreaChart

Filled trend for volumes or cumulative totals (traffic, signups); series stack. data [{x,y,series?}].

**Props**

- `component`: `{"const":"AreaChart"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `subtitle`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `format`: `{"anyOf":[{"type":"string","enum":["number","currency","percent","compact"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `unit`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `data`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"x":{"anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"y":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"series":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["x","y"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `stacked`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `highlight`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"AreaChart"}` (add the props needed for your content).

## BarChart

Compare categories. data [{x,y,series?}]; series grouped side by side, or stacked:true. horizontal for long labels.

**Props**

- `component`: `{"const":"BarChart"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `subtitle`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `format`: `{"anyOf":[{"type":"string","enum":["number","currency","percent","compact"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `unit`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `data`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"x":{"anyOf":[{"type":["string","number"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"y":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"series":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["x","y"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `stacked`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `horizontal`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `highlight`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"BarChart"}` (add the props needed for your content).

## PieChart

Part-to-whole. data [{label,value}]; donut:true for a ring with center total.

**Props**

- `component`: `{"const":"PieChart"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `subtitle`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `format`: `{"anyOf":[{"type":"string","enum":["number","currency","percent","compact"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `unit`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `data`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"value":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label","value"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `donut`: `{"anyOf":[{"type":"boolean"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `centerLabel`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"PieChart"}` (add the props needed for your content).

## Sparkline

Tiny trend with label and latest value; a compact KPI with history, fits in a Grid instead of Stat. values: numbers.

**Props**

- `component`: `{"const":"Sparkline"}`
- `label`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `values`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `delta`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tone`: `{"anyOf":[{"type":"string","enum":["positive","negative","default"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Sparkline"}` (add the props needed for your content).

## Heatmap

Matrix of values, e.g. day x hour. data [{x,y,value}] with x,y categories.

**Props**

- `component`: `{"const":"Heatmap"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `subtitle`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `height`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `format`: `{"anyOf":[{"type":"string","enum":["number","currency","percent","compact"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `unit`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `data`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"x":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"y":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"value":{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["x","y","value"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Heatmap"}` (add the props needed for your content).

## Diagram

Mermaid diagram: flows, sequences, states, architecture, timelines. Prefer over Svg.

**Props**

- `component`: `{"const":"Diagram"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `source`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `caption`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Diagram"}` (add the props needed for your content).

## A2UIBroken

Inline fallback for an invalid component.

**Props**

- `component`: `{"const":"A2UIBroken"}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"A2UIBroken"}` (add the props needed for your content).

## A2UIFrame

Pending component frame.

**Props**

- `component`: `{"const":"A2UIFrame"}`

Example component shape: `{"id":"example","component":"A2UIFrame"}` (add the props needed for your content).

## Provenance

Origin and method for a data block.

**Props**

- `component`: `{"const":"Provenance"}`
- `kind`: `{"anyOf":[{"type":"string","enum":["source","calculated","observed"]},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"Provenance"}` (add the props needed for your content).

## IopCard

Use IopCard when this component fits the content.

**Props**

- `component`: `{"const":"IopCard"}`
- `title`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `children`: `{"$ref":"common_types.json#/$defs/ChildList"}`

Example component shape: `{"id":"example","component":"IopCard"}` (add the props needed for your content).

## IopPill

Use IopPill when this component fits the content.

**Props**

- `component`: `{"const":"IopPill"}`
- `text`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `tone`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"IopPill"}` (add the props needed for your content).

## IopStepper

Use IopStepper when this component fits the content.

**Props**

- `component`: `{"const":"IopStepper"}`
- `steps`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `current`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"IopStepper"}` (add the props needed for your content).

## IopChoice

Use IopChoice when this component fits the content.

**Props**

- `component`: `{"const":"IopChoice"}`
- `label`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `options`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","properties":{"label":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]},"value":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},"required":["label","value"],"additionalProperties":false},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `value`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"IopChoice"}` (add the props needed for your content).

## IopTable

Use IopTable when this component fits the content.

**Props**

- `component`: `{"const":"IopTable"}`
- `columns`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `rows`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"object","additionalProperties":{"anyOf":[{},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `pills`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `bars`: `{"anyOf":[{"type":"array","items":{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `filterColumn`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `filterValue`: `{"anyOf":[{"type":"string"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`
- `maxRows`: `{"anyOf":[{"type":"number"},{"$ref":"common_types.json#/$defs/DataBinding"},{"$ref":"common_types.json#/$defs/FunctionCall"}]}`

Example component shape: `{"id":"example","component":"IopTable"}` (add the props needed for your content).
