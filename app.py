import streamlit as st

# ── Page config ──
st.set_page_config(page_title="Tic Tac Toe", page_icon="🎮", layout="centered")

# ── CSS ──
st.markdown("""
<style>
    h1 { text-align: center; font-size: 2.5rem; }
    .stButton > button {
        width: 100%;
        aspect-ratio: 1;
        font-size: 2.5rem;
        font-weight: 800;
        border-radius: 12px;
        transition: all 0.2s;
    }
    .stButton > button:hover {
        transform: scale(1.03);
        border-color: #6eb52f !important;
    }
    .score-box {
        background: #1a1c23;
        border-radius: 12px;
        padding: 16px;
        text-align: center;
        border: 1px solid #333;
    }
    .score-box h2 { margin: 0; font-size: 1rem; color: #888; }
    .score-box p { margin: 4px 0 0 0; font-size: 2rem; font-weight: 700; }
    .turn-indicator {
        text-align: center;
        font-size: 1.2rem;
        margin: 10px 0;
    }
    .win-box {
        background: linear-gradient(135deg, #6eb52f33, #6eb52f11);
        border: 2px solid #6eb52f;
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        margin: 16px 0;
    }
</style>
""", unsafe_allow_html=True)

# ── Session state ──
def init_game():
    """Reset board, keep scores."""
    st.session_state.board = [""] * 9
    st.session_state.current_player = "X"
    st.session_state.game_over = False
    st.session_state.winner = None
    st.session_state.win_line = []

def init_all():
    """Full reset including scores."""
    if "scores" in st.session_state:
        del st.session_state.scores
    init_game()

# Initialize on first load
if "board" not in st.session_state:
    st.session_state.board = [""] * 9
    st.session_state.current_player = "X"
    st.session_state.game_over = False
    st.session_state.winner = None
    st.session_state.win_line = []
if "scores" not in st.session_state:
    st.session_state.scores = {"X": 0, "O": 0, "Draws": 0}

WIN_LINES = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],  # cols
    [0, 4, 8], [2, 4, 6],              # diags
]

def check_win(board):
    for line in WIN_LINES:
        a, b, c = line
        if board[a] and board[a] == board[b] == board[c]:
            return board[a], line
    return None, []

def move(i):
    """Place a piece and check game state."""
    if st.session_state.game_over:
        return
    if st.session_state.board[i] != "":
        return

    st.session_state.board[i] = st.session_state.current_player
    winner, line = check_win(st.session_state.board)

    if winner:
        st.session_state.winner = winner
        st.session_state.win_line = line
        st.session_state.game_over = True
        st.session_state.scores[winner] += 1
    elif "" not in st.session_state.board:
        st.session_state.winner = "Draw"
        st.session_state.game_over = True
        st.session_state.scores["Draws"] += 1
    else:
        st.session_state.current_player = "O" if st.session_state.current_player == "X" else "X"

# ── UI ──
st.title("🎮 Tic Tac Toe")

# Scoreboard
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(f'<div class="score-box"><h2>❌ X</h2><p>{st.session_state.scores["X"]}</p></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="score-box"><h2>🤝 Draws</h2><p>{st.session_state.scores["Draws"]}</p></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="score-box"><h2>⭕ O</h2><p>{st.session_state.scores["O"]}</p></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Turn indicator or game result
if st.session_state.game_over:
    if st.session_state.winner == "Draw":
        st.markdown('<div class="win-box"><h2>🤝 Draw!</h2></div>', unsafe_allow_html=True)
    else:
        emoji = "❌" if st.session_state.winner == "X" else "⭕"
        st.markdown(f'<div class="win-box"><h2>{emoji} {st.session_state.winner} Wins!</h2></div>', unsafe_allow_html=True)
else:
    emoji = "❌" if st.session_state.current_player == "X" else "⭕"
    st.markdown(f'<div class="turn-indicator">{emoji} <b>{st.session_state.current_player}</b>\'s turn</div>', unsafe_allow_html=True)

# Board
for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        i = row * 3 + col
        cell = st.session_state.board[i]
        label = cell if cell else " "
        is_winning = i in st.session_state.win_line
        disabled = st.session_state.game_over or cell != ""

        with cols[col]:
            if disabled:
                btn_style = "primary" if is_winning else "secondary"
                st.button(label, key=f"c{i}", disabled=True, type=btn_style, use_container_width=True)
            else:
                st.button(label, key=f"c{i}", on_click=move, args=(i,), use_container_width=True)

# ── New Game ──
st.markdown("<br>", unsafe_allow_html=True)

# New Game button — immediately visible, right below board
if st.button("🔄 New Game", use_container_width=True, type="primary"):
    init_game()
    st.rerun()

if st.button("🗑️ Reset All", use_container_width=True):
    init_all()
    st.rerun()
