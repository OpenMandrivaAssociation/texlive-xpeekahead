%global tl_name xpeekahead
%global tl_revision 77050

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.3a
Release:	%{tl_revision}.1
Summary:	A simple way for peeking ahead after commands and environments
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/xpeekahead
License:	lppl1.3c agpl3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xpeekahead.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/xpeekahead.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package offers a few commands aiming at peeking ahead after
environments and commands in simple cases.

