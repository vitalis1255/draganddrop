{%extends ("layout.html")%}
{%block content%}
<html>
    <head>
        <meta http-equiv="content-type" content="text/html;charset=utf-8">
        <title>Home Page</title>
        <link rel="stylesheet" href="{{url_for('static',filename='css/mine.css')}}"/>
        <style type="text/css" media="screen">
            body{background-color: #E67B34;
            }
        </style>
    <script type="text/javascript">
        /*How to comment in javascript*/
        /*write something here...*/
        /* Here we use JavaScript to hook up some of these events on a draggable box and a drop area:*/
        var drag = document.getElementById("dragbox");
        drag.addEventListener("dragstart",dragstart,false);
        drag.addEventListener("dragend",dragend,false);
        
        var drop = document.getElementById("dropzone");
        drop.addEventListener("dragenter",dragenter,false);
        drop.addEventListener("dragleave",dragleave,false);
        drop.addEventListener("dragover",dragover,false);
        drop.addEventListener("drop",drops,false);
    </script>
    </head>
    <body>
        <!--How to comment in html-->
        <header>
            <h1> The draggable Attribute and the Drag and Drop API</h1>
        </header>
        <!--
         HTML5 introduces drag and drop natively to the browser. Drag and drop has long been 
         implemented with JavaScript code that was not designed specifically for that purpose. Now 
         the logic is made much easier and cleaner as the HTML5 specification includes an attribute 
         and events that are intended exclusively for drag and drop.
         In order to drag an item, the element must have the draggable attribute set to true:
        -->
         <div id="dragme" class="box" draggable="true">I am a draggable div</div>
         <!--Everything else must be configured via javascript.
          There are several new events for drag and drop. These are attached to HTML elements just as any other event using 
          addEventListener() or attachEvent().
           The following events are attached to the item that will be dragged:
           • dragstart: The drag has begun.
           • drag: The element is being moved.
           • dragend: The drag has completed.

            The rest of the events are attached to the drop area:
            • dragenter: The element is dragged into the drop area.
            • dragover: The element is dragged into the drop area. The default behavior here is 
            to cancel the drop, so it is necessary to hook up this event and then return false or 
            call preventDefault() to cancel the default behavior.
            • dragleave: The element is dragged out of the drop area.
            • drop: The element is dropped in the drop area.
            Each of these events contains a new event property called dataTransfer. This property is 
            used to customize the drag and drop and to pass data from the drag element to the drop 
            element. It supports the following properties itself:
            • dropEffect: Indicates the type of drag and drop expected for the drop zone. If it 
            does not match the effectAllowed set in the drag element, then the drop will be 
            canceled. The options are none, copy, link, and move; for example:
            e.dataTransfer.dropEffect = "copy";
            • effectAllowed: Indicates the types of drag and drop that the dragging element 
            will allow. If it does not match the dropEffect in the drop zone, then the drop will 
            be canceled. The options are none, copy, copyLink, copyMove, link, linkMove, 
            move, all, and uninitialized; for example:
            e.dataTransfer.effectAllowed = "move";
            • types: Presents a list of content types that the draggable data contains:
            if (e.dataTransfer.types.contains("text/html")){ 
            //do something; 
            }
            • clearData(): Resets the data in the drag element.
            e.dataTransfer.clearData();
            • setData(format,data): Sets data to be sent to the drop zone. The format field 
            expects a string to indicate the format of the data being passed.
            e.dataTransfer.setData("text/plain","Simple String"); 
            e.dataTransfer.setData("text/html","<strong>HTML String</strong>");
            • getData(format): Fetches the data set by the drag item. Only returns the data 
            that matches the format type.
            e.dataTransfer.getData("text/html"); //returns <strong>HTML String</
            strong>
            • setDragImage(element,x,y): When an item is being dragged, it is possible for 
            the drag shadow to be set to any element. It can be an element on the page, an image, 
            a newly created element, or even a canvas drawing. The x,y coordinates indicate 
            where the mouse should attach to the shadow.
            e.dataTransfer.setDragImage(document.getElementById("shadowimage",10,
            10));
         -->
        
</body>
</html>
{%endblock%}
