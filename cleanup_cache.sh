#!/bin/zsh

# 清理用户级缓存（更安全）
rm -rf ~/Library/Caches/*
rm -rf ~/.cache/*
rm -rf ~/.npm/*
rm -rf ~/.pip/cache/*
echo "缓存清理完成"