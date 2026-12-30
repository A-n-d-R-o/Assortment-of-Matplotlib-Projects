/*
RIEMANN SUM STRIP PLOTTER
*/

"use strict";

class Riemann extends Plot {

    // draw integration bound lines
    draw_bounds(lower, upper) {

        this.lower = lower;
        this.upper = upper;

        // draw each bound line
        this.draw_vert(lower);
        this.draw_vert(upper);
    }

    // draw Riemann sum strips and return total area
    sum(rule, strips, expr=this.expr, lower=this.lower, upper=this.upper) {

        this.rule = rule;
        this.strip = strips;
        this.area = 0;

        // calculate width of each strip
        const width = (upper - lower) / strips;

        // loop over and build each strip
        for (let n = 0; n < strips; ++n) {

            // find x and f(x) values for strip sample
            const x = lower + (n + rule) * width;
            const height = eval(expr);

            // add strip area to running total area
            this.area += width * height;

            // plot strip
            ctx.beginPath();
            ctx.rect(
                this.x_pixel(lower + n * width), 
                this.y_pixel(0), 
                this.x_pixel_dist(width), 
                this.y_pixel_dist(height)
            );

            // colour strips depending on signed area
            ctx.fillStyle = height > 0 
                          ? "rgba(25, 25, 110, 0.7)" 
                          : "rgba(90, 160, 230, 0.7)";
            ctx.fill();

            ctx.strokeStyle = "rgba(70, 70, 150, 0.8)";
            ctx.lineWidth = 0.5;
            ctx.stroke();
        }

        return this.area;
    }

    // clear all strips and redraw canvas
    clear_strips() {

        ctx.clearRect(0, 0, canvas.width, canvas.height);

        this.draw_axes();
        this.draw_func(this.expr);
        this.draw_bounds(this.lower, this.upper);
    }

    // animate Riemann sum strips
    animate_sum(rule, fps=5, start_strips=0, end_strips=Infinity) {

        this.rule = rule;
        this.fps = fps;
        this.strip = start_strips;
        this.end_strips = end_strips;

        this.animating = true;

        const animate = () => {

            if (!this.animating) return;

            // clear and redraw canvas each frame
            this.clear_strips();
            const area = this.sum(rule, this.strip);

            // update strips and area values in control panel
            document.getElementById("strips").value = this.strip;
            sessionStorage.setItem("strips", this.strip);
            document.getElementById("area").textContent = area.toPrecision(5);

            ++this.strip;

            if (this.strip <= end_strips)
                setTimeout(animate, 1000 / fps);
            else
                this.animating = false;
        };

        animate();
    }

    // toggle animation
    toggle_animation() {
        
        if (this.animating) {
            this.animating = false;
            return;
        }

        // loop over animation when reached end
        if (this.strip > this.end_strips)
            this.strip = 1;

        // resume animation
        this.animate_sum(
            this.rule, 
            this.fps, 
            this.strip, 
            this.end_strips
        );
    }
}

globalThis.Riemann = Riemann;