/*
HANDLE INTERACTIVITY
*/

"use strict";

// make element draggable
function draggable(element, handle) {

    // drag by handle
    handle.addEventListener("mousedown", start_drag)

    // store mouse and element positions
    let mouse_x = undefined;
    let mouse_y = undefined;
    let element_x = undefined;
    let element_y = undefined;

    // initial positions before dragging
    function start_drag(event) {

        event.preventDefault();

        mouse_x = event.clientX;
        mouse_y = event.clientY;
        element_x = element.offsetLeft;
        element_y = element.offsetTop;

        document.addEventListener("mousemove", drag);
        document.addEventListener("mouseup", stop_drag);
    }

    // drag element
    function drag(event) {

        const x_change = event.clientX - mouse_x;
        const y_change = event.clientY - mouse_y;

        element.style.left = `${element_x + x_change}px`;
        element.style.top  = `${element_y + y_change}px`;
    }

    // stop dragging
    function stop_drag() {
        document.removeEventListener("mousemove", drag);
        document.removeEventListener("mouseup", stop_drag);
    }
}