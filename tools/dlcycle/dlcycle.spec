Name:           dlcycle
Version:        0.1.0
Release:        1
Summary:        Measure ARM library residency and allocator state across load cycles
Group:          Development/Tools
License:        Proprietary
Source0:        %{name}-%{version}.tar.gz
BuildRequires:  glibc-devel
BuildRequires:  make
%if 0%{?dlcycle_gcc}
BuildRequires:  gcc-c++
%else
BuildRequires:  clang
%endif

%description
Research harness and load-cycle test modules for 32-bit ARM.

%prep
%setup -q

%build
%if 0%{?dlcycle_gcc}
compiler=gcc
cxx=g++
%else
compiler=clang
cxx=clang++
%endif
make -j1 -C tools/dlcycle CC="$compiler" CXX="$cxx"
%if 0%{?dlcycle_mtrace}
make -j1 -C tools/dlcycle CC="$compiler" CXX="$cxx" dlcycle-mtrace libplain_no_needed.so
%endif
%if 0%{?dlcycle_gcc}
g++ -O2 -Wall -Wextra -Werror -fno-gnu-unique -shared -fPIC \
    -o tools/dlcycle/libunique_no_gnu.so tools/dlcycle/modules/unique.cc
%endif

%install
install -d %{buildroot}%{_libexecdir}/dlcycle
install -m 0755 tools/dlcycle/dlcycle tools/dlcycle/lib*.so \
    %{buildroot}%{_libexecdir}/dlcycle/
%if 0%{?dlcycle_mtrace}
install -m 0755 tools/dlcycle/dlcycle-mtrace %{buildroot}%{_libexecdir}/dlcycle/
%endif

%files
%{_libexecdir}/dlcycle/
