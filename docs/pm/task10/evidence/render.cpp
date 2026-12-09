#include "thorvg_capi.h"
#include <cstdio>
int main() {
    uint32_t pixel[256] = {};
    if (tvg_engine_init(0)) return 1;
    auto canvas = tvg_swcanvas_create(TVG_ENGINE_OPTION_DEFAULT);
    auto shape = tvg_shape_new();
    if (!canvas || !shape || tvg_swcanvas_set_target(canvas, pixel, 16, 16, 16,
             TVG_COLORSPACE_ABGR8888) || tvg_shape_append_rect(shape, 4, 4, 8, 8, 0, 0, true)
        || tvg_shape_set_fill_color(shape, 255, 0, 0, 255) || tvg_canvas_add(canvas, shape)
        || tvg_canvas_draw(canvas, true) || tvg_canvas_sync(canvas)) return 2;
    for (int i = 0; i < 256; ++i) {
        unsigned expected = (i % 16 >= 4 && i % 16 < 12 && i / 16 >= 4 && i / 16 < 12)
                          ? 0xff0000ffU : 0;
        if (pixel[i] != expected) return 3;
    }
    if (tvg_canvas_destroy(canvas) || tvg_engine_term()) return 4;
    puts("256/256 pixels correct");
}
