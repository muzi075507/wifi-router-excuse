import subprocess, sys

from main import CANDIDATES, LIMIT, pick_winner, score, score_breakdown, validate_line


def test_runs():
    r = subprocess.run([sys.executable, 'main.py'], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip()


def test_winner_is_single_line_within_limit():
    winner = pick_winner()
    assert winner == CANDIDATES[0]
    assert len(winner) == 117 <= LIMIT
    assert '\n' not in winner


def test_all_candidates_valid_and_winner_scores_highest():
    for c in CANDIDATES:
        assert validate_line(c) == c
    assert score(pick_winner()) == max(score(c) for c in CANDIDATES)


def test_score_breakdown_dimensions():
    b = score_breakdown(CANDIDATES[0])
    assert b['voice'] > 0 and b['surprise'] > 0 and b['brevity'] < 0
    assert abs(b['total'] - (b['voice'] + b['surprise'] + b['brevity'])) < 1e-9
    assert score_breakdown('x' * (LIMIT + 1))['total'] == -1.0


def test_validate_line_rejects_bad_input():
    for bad in ('', '   ', 'two\nlines', 'x' * (LIMIT + 1), None):
        try:
            validate_line(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f'should reject {bad!r}')


if __name__ == '__main__':
    for name, fn in sorted(globals().items()):
        if name.startswith('test_'):
            fn()
            print('ok', name)
