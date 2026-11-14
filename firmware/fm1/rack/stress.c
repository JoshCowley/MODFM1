/* FM1 Rack firmware: each preset played hard, to find where it crackles, measured on a computer.
 *   stress [preset]  per preset: a busy phrase at full velocity (six-note chords, restruck before they end, more
 *                    notes than voices, so voices are stolen): the loudest sample before the output limit, how
 *                    many samples reached it, and the render's time per block against the slowest block
 * Built by build_host.sh beside audition (update 60). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include "rack_core.c"

#define SR 44100
#define FR 256
#define LEN (SR * 8)
static int32_t lr[2 * LEN];
static double bt[5][LEN / FR];
static int runs = 5;
static const int CH[4][6] = {{36, 48, 55, 60, 64, 67}, {33, 45, 52, 57, 60, 64}, {29, 41, 48, 53, 57, 65},
                             {31, 43, 50, 55, 59, 62}};

static double now_us(void)
{
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC, &t);
    return t.tv_sec * 1e6 + t.tv_nsec / 1e3;
}

int main(int argc, char **argv)
{
    int k, b, i;
    for (k = 0; k < NPRESETS; k++) {
        int clip = 0, ci = -1;
        float peak = 0;
        double tot = 0, mx = 0;
        int run;
        if (argc > 1 && atoi(argv[1]) != k) continue;
        for (run = 0; run < runs; run++) {
        tot = 0; mx = 0; ci = -1; clip = 0;
        rk_seed(0x21u);
        rc_pause(); rc_load(k); rc_resume();
        rc_audio.peak = 0;
        for (b = 0; b + FR <= LEN; b += FR) {
            int beat = b / (SR / 4);                 /* a chord every 250 ms, held 400 ms: they overlap */
            double t0;
            if (b % (SR / 4) < FR) {
                int c = beat & 3;
                if (ci >= 0)
                    for (i = 0; i < 6; i++) rc_note_off(CH[ci][i]);
                for (i = 0; i < 6; i++) rc_note_on(CH[c][i] + ((beat >> 2) & 1) * 12, 1.0f);
                ci = c;
            }
            t0 = now_us();
            rc_render(lr + 2 * b, FR, 8388607.0f);
            t0 = now_us() - t0;
            bt[run][b / FR] = t0;
        }
        }
        {   /* each block's time: the least of the runs (the computer's own interruptions taken out) */
            int j, nb = LEN / FR, on = 0;
            double ms = 0;
            for (j = 0; j < nb; j++) {
                double m = bt[0][j];
                for (run = 1; run < runs; run++) if (bt[run][j] < m) m = bt[run][j];
                tot += m;
                if (m > mx) { mx = m; on = (j * FR) % (SR / 4) < FR; }
                (void)ms;
            }
            ci = on;
        }
        for (i = 0; i < 2 * LEN; i++)
            if (abs(lr[i]) >= 8388600) clip++;
        peak = rc_audio.peak;
        printf("%2d %-16s %-5s peak %5.2f  clipped %6d  render %5.1f us avg %6.1f max (x%.1f%s)  voices %d\n", k, PRESETS[k].name,
               PRESETS[k].cat, peak, clip, tot / (LEN / FR), mx, mx / (tot / (LEN / FR)), ci ? ", a chord starts" : "", rc_patch.voices_now);
        if (argc > 2) { FILE *f = fopen(argv[2], "wb"); fwrite(lr, 4, 2 * LEN, f); fclose(f); }
    }
    return 0;
}
