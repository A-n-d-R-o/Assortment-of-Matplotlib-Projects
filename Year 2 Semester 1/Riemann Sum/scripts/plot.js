/*
BASIC CANVAS PLOTTING
*/

"use strict";

const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

canvas.width = window.innerWidth;
canvas.height = window.innerHeight;

// move origin to bottom left
ctx.translate(0, canvas.height);

// make positive y direction be upwards
ctx.scale(1, -1)

class Plot {

    // create plot with specified limits
    constructor(x_lims, y_lims) {

        // plot limits
        [this.left, this.right] = x_lims;
        [this.bottom, this.top] = y_lims;

        // plot dimensions
        this.x_range = this.right - this.left;
        this.y_range = this.top - this.bottom;
    }

    // convert true values to pixel numbers
    x_pixel(x_value) {
        return (x_value - this.left) / this.x_range * canvas.width;
    }
    y_pixel(y_value) {
        return (y_value - this.bottom) / this.y_range * canvas.height;
    }

    // convert pixel numbers to true values
    x_value(x_pixel) {
        return x_pixel / canvas.width * this.x_range + this.left;
    }
    y_value(y_pixel) {
        return y_pixel / canvas.height * this.y_range + this.bottom;
    }

    // convert true distances to number of pixels
    x_pixel_dist(x_dist) {
        return x_dist / this.x_range * canvas.width;
    }
    y_pixel_dist(y_dist) {
        return y_dist / this.y_range * canvas.height;
    }

    // draw axes on plot, intersecting at origin value
    draw_axes() {

        ctx.strokeStyle = "rgba(200, 200, 200, 0.8)";
        ctx.lineWidth = 1;

        // x-axis
        ctx.beginPath();
        ctx.moveTo(0, this.y_pixel(0));
        ctx.lineTo(canvas.width, this.y_pixel(0));
        ctx.stroke();

        // y-axis
        ctx.beginPath();
        ctx.moveTo(this.x_pixel(0), 0);
        ctx.lineTo(this.x_pixel(0), canvas.height);
        ctx.stroke();
    }

    // draw function on plot
    draw_func(expr) {

        this.expr = expr;

        let x = undefined;
        let y = undefined;

        ctx.lineWidth = 2;
        ctx.beginPath();

        // draw function for each pixel
        for (let pixel = 0; pixel <= canvas.width; ++pixel) {

            // true x and y values for pervious pixel
            const x_0 = x;
            const y_0 = y;

            // find true x and y values for current pixel input
            x = this.x_value(pixel);
            y = eval(expr);

            // avoid vertical (very steep) lines at undefined points
            const gradient = (y - y_0) / (x - x_0);

            if (Math.abs(gradient) < 10e2)
                ctx.strokeStyle = "red";
            else { // draw line invisible
                ctx.stroke();
                ctx.strokeStyle = "rgba(0, 0, 0, 0)";
                ctx.beginPath();
            }

            // plot point
            if (pixel == 0)
                ctx.moveTo(pixel, this.y_pixel(y));
            else
                ctx.lineTo(pixel, this.y_pixel(y))
        }
        ctx.stroke();
    }

    // draw vertical line
    draw_vert(x_value) {

        ctx.strokeStyle = "yellow";
        ctx.lineWidth = 1;
        ctx.setLineDash([10, 5]);

        ctx.beginPath();
        ctx.moveTo(this.x_pixel(x_value), 0);
        ctx.lineTo(this.x_pixel(x_value), canvas.height);
        ctx.stroke();

        ctx.setLineDash([]);
    }
}

globalThis.Plot = Plot;