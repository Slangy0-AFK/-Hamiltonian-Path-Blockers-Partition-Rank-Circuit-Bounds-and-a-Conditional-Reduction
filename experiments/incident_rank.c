#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define PRIME 1000003
#define MAX_V 6
#define MAX_A (2 * (MAX_V - 1))
#define MAX_ROWS (1 << (MAX_A - 1))
#define MAX_PATHS 720

struct path {
    unsigned a;
    unsigned b;
};

static int v, edge_a[MAX_V][MAX_V], edge_b[MAX_V][MAX_V];
static int na, nb, npaths, perm[MAX_V], used[MAX_V];
static struct path paths[MAX_PATHS];
static int basis[MAX_ROWS][MAX_ROWS], present[MAX_ROWS];

static void generate_paths(int depth)
{
    if (depth == v) {
        unsigned a = 0, b = 0;
        for (int i = 0; i + 1 < v; ++i) {
            int u = perm[i], w = perm[i + 1];
            if (edge_a[u][w] >= 0)
                a |= 1U << edge_a[u][w];
            else
                b |= 1U << edge_b[u][w];
        }
        paths[npaths++] = (struct path){a, b};
        return;
    }
    for (int i = 0; i < v; ++i) {
        if (!used[i]) {
            used[i] = 1;
            perm[depth] = i;
            generate_paths(depth + 1);
            used[i] = 0;
        }
    }
}

static int power(int base, int exponent)
{
    int result = 1;
    while (exponent) {
        if (exponent & 1)
            result = (int)((int64_t)result * base % PRIME);
        base = (int)((int64_t)base * base % PRIME);
        exponent >>= 1;
    }
    return result;
}

static int add_column(unsigned b, int rows)
{
    unsigned char h[1 << MAX_A] = {0};
    int column[MAX_ROWS];
    int all_a = 1 << na;
    for (int i = 0; i < npaths; ++i)
        if ((paths[i].b & b) == paths[i].b)
            h[paths[i].a] = 1;
    for (int bit = 0; bit < na; ++bit)
        for (int a = 0; a < all_a; ++a)
            if (a & (1 << bit))
                h[a] |= h[a ^ (1 << bit)];
    for (int i = 0; i < rows; ++i)
        column[i] = h[(i << 1) | 1] && !h[i << 1];

    for (int pivot = 0; pivot < rows; ++pivot) {
        int value = column[pivot];
        if (!value)
            continue;
        if (!present[pivot]) {
            int inverse = power(value, PRIME - 2);
            for (int j = pivot; j < rows; ++j)
                basis[pivot][j] = (int)((int64_t)column[j] * inverse % PRIME);
            present[pivot] = 1;
            return 1;
        }
        for (int j = pivot; j < rows; ++j) {
            int64_t difference = column[j] - (int64_t)value * basis[pivot][j];
            column[j] = (int)(difference % PRIME);
            if (column[j] < 0)
                column[j] += PRIME;
        }
    }
    return 0;
}

int main(int argc, char **argv)
{
    if (argc != 2 || strlen(argv[1]) != 1 || argv[1][0] < '3' || argv[1][0] > '6') {
        fprintf(stderr, "Usage: %s V (3 <= V <= 6)\n", argv[0]);
        return 2;
    }
    v = argv[1][0] - '0';
    memset(edge_a, -1, sizeof edge_a);
    memset(edge_b, -1, sizeof edge_b);
    edge_a[0][1] = na++;
    for (int u = 0; u < v; ++u)
        for (int w = 0; w < v; ++w)
            if (u != w && !(u == 0 && w == 1)) {
                if (u == 0 || w == 0)
                    edge_a[u][w] = na++;
                else
                    edge_b[u][w] = nb++;
            }
    generate_paths(0);

    int rows = 1 << (na - 1);
    int ceiling = rows - 2;
    if (ceiling > (1 << nb))
        ceiling = 1 << nb;
    unsigned total = 1U << nb;
    unsigned state = 0x12345678U;
    unsigned limit = v == 6 ? 50000U : total;
    int rank = 0;
    unsigned checked = 0;
    while (checked < limit && rank < ceiling) {
        unsigned b;
        if (v == 6) {
            state ^= state << 13;
            state ^= state >> 17;
            state ^= state << 5;
            b = state & (total - 1);
        } else {
            b = checked;
        }
        rank += add_column(b, rows);
        ++checked;
    }
    printf("v=%d rank=%d columns=%u (%s)\n", v, rank, checked,
           rank == ceiling ? "ceiling attained" :
           checked == total ? "all columns" : "lower bound only");
    return 0;
}
