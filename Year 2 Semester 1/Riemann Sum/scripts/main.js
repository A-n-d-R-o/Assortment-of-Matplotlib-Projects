/*
HADNLE USER INPUT TO CREATE RIEMANN SUM SIMULATION
*/

"use strict";

let rmn = undefined;

function update() {

    // get user input
    const data = input_data();

    // clear canvas
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // create plot and Riemann strips
    rmn = new Riemann(
        [data.left, data.right],
        [data.bottom, data.top]
    );
    rmn.draw_axes();
    rmn.draw_func(data.expr);
    rmn.draw_bounds(data.lower, data.upper);
    const area = rmn.sum(data.rule, data.strips);
    
    // display strips area
    document.getElementById("area").textContent = area.toPrecision(5);
}

// update plot when update button clicked
const update_button = document.getElementById("update_button");
update_button.addEventListener("click", () => rmn.animating = false);
update_button.addEventListener("click", update);

// make control panel interactive
draggable(
    document.getElementById("control_panel"),
    document.getElementById("panel_header")
);

update();

// toggle animation with mouse click
canvas.addEventListener("click", () => {
    rmn.toggle_animation();
});