Name:           policycoreutils
Version:        3.8.1
Release:        1%{?dist}

Summary:        Utilities for managing SELinux policies
Summary(ru):    Утилиты для управления политиками SELinux

License:        Public Domain
URL:            https://github.com/SELinuxProject/selinux/wiki
Source0:        https://github.com/SELinuxProject/selinux/releases/download/%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ GРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  libsemanage-devel = %{version}

Requires:       libsemanage = %{version}

%description
policycoreutils provides a set of tools for managing and configuring SELinux
policies. These utilities help administrators control SELinux settings and
assist in diagnosing and troubleshooting SELinux-related issues.

%description -l ru
Пакет policycoreutils содержит набор утилит для управления и настройки политик
безопасности SELinux. Эти утилиты позволяют администраторам управлять параметрами
SELinux, а также диагностировать и устранять проблемы, связанные с SELinux.

%prep
%autosetup -p1

%build
%make_build

%install
make DESTDIR="%{buildroot}" LIBDIR="%{_libdir}" SHLIBDIR="%{_lib}" \
     BINDIR="%{_bindir}" SBINDIR="%{_sbindir}" %{?_smp_mflags} install

rm -rf %{buildroot}%{_datadir}/locale \
       %{buildroot}%{_mandir}/ru

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%{_bindir}/*
%{_sbindir}/*
%{_libexecdir}/*
%config(noreplace) %{_sysconfdir}/sestatus.conf
%{_datadir}/bash-completion/*
%{_mandir}/man1/*
%{_mandir}/man5/*
%{_mandir}/man8/*
%config(noreplace) %{_sysconfdir}/pam.d/newrole
%config(noreplace) %{_sysconfdir}/pam.d/run_init

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 3.8.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
