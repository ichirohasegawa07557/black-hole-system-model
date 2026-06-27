#include <math.h>
#include <stdio.h>
#include <stdlib.h>

#define G 1.0
#define M 1.0
#define RS 2.0

typedef struct { double x; double y; } Vec2;

Vec2 acc(Vec2 p) {
    double r = sqrt(p.x * p.x + p.y * p.y);
    Vec2 a = {0.0, 0.0};
    if (r <= RS * 1.001) return a;
    double mag = G * M / ((r - RS) * (r - RS));
    a.x = -mag * p.x / r;
    a.y = -mag * p.y / r;
    return a;
}

double energy(Vec2 p, Vec2 v) {
    double r = sqrt(p.x * p.x + p.y * p.y);
    double kinetic = 0.5 * (v.x * v.x + v.y * v.y);
    double potential = -G * M / fmax(r - RS, 1e-9);
    return kinetic + potential;
}

int main(int argc, char **argv) {
    const char *out_path = "../results/c_orbit.csv";
    if (argc > 1) out_path = argv[1];

    FILE *fp = fopen(out_path, "w");
    if (!fp) {
        fprintf(stderr, "Could not open output file: %s\\n", out_path);
        return 1;
    }

    double dt = 0.015;
    int steps = 2600;
    Vec2 p = {11.0, 0.0};
    Vec2 v = {0.0, 0.31};

    fprintf(fp, "step,time,x,y,vx,vy,radius,energy,status\\n");

    for (int i = 0; i < steps; i++) {
        double r = sqrt(p.x * p.x + p.y * p.y);
        const char *status = "running";
        if (r <= RS * 1.02) status = "plunged";
        else if (r > 80.0) status = "escaped";

        fprintf(fp, "%d,%.8f,%.12f,%.12f,%.12f,%.12f,%.12f,%.12f,%s\\n",
                i, i * dt, p.x, p.y, v.x, v.y, r, energy(p, v), status);

        if (status[0] != 'r') break;

        Vec2 a0 = acc(p);
        Vec2 vhalf = {v.x + 0.5 * dt * a0.x, v.y + 0.5 * dt * a0.y};
        Vec2 pnew = {p.x + dt * vhalf.x, p.y + dt * vhalf.y};
        Vec2 a1 = acc(pnew);
        Vec2 vnew = {vhalf.x + 0.5 * dt * a1.x, vhalf.y + 0.5 * dt * a1.y};
        p = pnew;
        v = vnew;
    }

    fclose(fp);
    return 0;
}
