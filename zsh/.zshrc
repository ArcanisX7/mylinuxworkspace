# History
HISTFILE=~/.zsh_history
HISTSIZE=10000
SAVEHIST=10000
setopt hist_ignore_dups share_history

# Completion
autoload -Uz compinit && compinit
zstyle ':completion:*' menu select

# Emacs-style line editing (Ctrl+A, Ctrl+E, ...)
bindkey -e

# Plugins from Debian packages
source /usr/share/zsh-autosuggestions/zsh-autosuggestions.zsh
source /usr/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh

# Prompt
eval "$(starship init zsh)"
