%global tl_name floatrowbytocbasic
%global tl_revision 67946

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	An enhancement to package floatrow using package tocbasic
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/floatrowbytocbasic
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/floatrowbytocbasic.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/floatrowbytocbasic.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/floatrowbytocbasic.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package adds usage of package tocbasic to package floatrow. This
not only improves compatibility with KOMA-Script but also adds several
new features to floatrow like optional automatic entries to the table of
contents for the lists of new floats, optional numbering of the lists of
new floats etc.

