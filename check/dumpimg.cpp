// Runs a token file through a model in ubatches and saves named tensors of every ubatch.
// usage: dump model.gguf text.txt outdir n_tokens n_ubatch name1,name2,...
#include "llama.h"
#include "mtmd.h"
#include "mtmd-helper.h"
#include "ggml-backend.h"
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <set>
#include <sstream>
#include <string>
#include <vector>
struct st { std::set<std::string> names; std::string dir; int ub = 0; std::string first; bool tail = false; };
static bool cb(ggml_tensor * t, bool ask, void * ud) {
    auto * s = (st *) ud;
    if (!s->names.count(t->name)) return false;
    if (!s->tail && t->name[0] != 'K' && t->name[0] != 'V') return false;   // keys and values of every step, the rest only for the last picture
    if (ask) return true;

    GGML_ASSERT(ggml_is_contiguous(t));
    std::vector<char> buf(ggml_nbytes(t));
    ggml_backend_tensor_get(t, buf.data(), 0, buf.size());
    std::string f = s->dir + "/" + std::to_string(s->ub) + "_" + t->name;
    std::ofstream(f + ".bin", std::ios::binary).write(buf.data(), buf.size());
    std::ofstream(f + ".txt") << ggml_type_name(t->type) << " " << t->ne[3] << " " << t->ne[2] << " " << t->ne[1] << " " << t->ne[0] << "\n";
    return true;
}
// usage: dumpimg model.gguf mmproj.gguf framedir first count outdir names      (first name = first tensor computed in a ubatch)
int main(int argc, char ** argv) {
    st s; s.dir = argv[6]; std::stringstream ss(argv[7]); std::string x;
    while (std::getline(ss, x, ',')) { if (s.first.empty()) s.first = x; s.names.insert(x); }
    ggml_backend_load_all();
    auto mp = llama_model_default_params(); mp.n_gpu_layers = 99;
    auto * m = llama_model_load_from_file(argv[1], mp); if (!m) return 2;
    auto cp = llama_context_default_params(); cp.n_ctx = atoi(argv[5]) * 118 + 4096; cp.n_batch = 2048; cp.n_ubatch = 128; cp.n_seq_max = 1;
    cp.flash_attn_type = LLAMA_FLASH_ATTN_TYPE_ENABLED; cp.cb_eval = cb; cp.cb_eval_user_data = &s;
    auto * c = llama_init_from_model(m, cp); if (!c) return 4;
    auto * mc = mtmd_init_from_file(argv[2], m, mtmd_context_params_default()); if (!mc) return 5;
    llama_pos past = 0; int first = atoi(argv[4]), n = atoi(argv[5]);
    for (int i = first; i < first + n; i++) {
        s.tail = i == first + n - 1;
        char f[600]; snprintf(f, sizeof f, "%s/%05d.jpg", argv[3], i);
        auto w = mtmd_helper_bitmap_init_from_file(mc, f, false, {}); if (!w.bitmap) return 6;
        std::string t = std::to_string(i * 2 / 60) + ":" + std::to_string(i * 2 % 60) + mtmd_default_marker();
        mtmd_input_text in{t.c_str(), t.size(), false, true}; auto * ch = mtmd_input_chunks_init();
        const mtmd_bitmap * b = w.bitmap;
        if (mtmd_tokenize(mc, ch, &in, &b, 1)) return 7;
        // the last piece is the picture's closing token: stop before it on the last frame, so that the last ubatch is the picture
        for (size_t k = 0; k < mtmd_input_chunks_size(ch) - (i == first + n - 1); k++)
            if (mtmd_helper_eval_chunk_single(mc, c, mtmd_input_chunks_get(ch, k), past, 0, 2048, false, &past)) return 8; else s.ub++;
        mtmd_input_chunks_free(ch); mtmd_bitmap_free(w.bitmap);
    }
    printf("ok, %d ubatches, last position %d\n", s.ub, past);
}
