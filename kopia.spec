# Copyright 2027 Wong Hoi Sing Edison <hswong3i@pantarei-design.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

%global debug_package %{nil}

%global source_date_epoch_from_changelog 0

Name: kopia
Epoch: 100
Version: 0.23.1
Release: 1%{?dist}
Summary: Incremental backup tool with encryption, compression and deduplication
License: Apache-2.0
URL: https://github.com/kopia/kopia/tags
Source0: %{name}_%{version}.orig.tar.gz
BuildRequires: golang-1.27
BuildRequires: glibc-static

%description
Kopia is a fast and secure open-source backup/restore tool that allows
you to create encrypted snapshots of your data and save the snapshots to
remote or cloud storage of your choice, to network-attached storage or
server, or locally on your machine. Kopia does not 'image' your whole
machine. Rather, Kopia allows you to backup/restore any and all
files/directories that you deem are important or critical.

%prep
%autosetup -T -c -n %{name}_%{version}-%{release}
tar -zx -f %{S:0} --strip-components=1 -C .

%build
mkdir -p bin
set -ex && \
    export CGO_ENABLED=1 && \
    go build \
        -mod vendor -buildmode pie -v \
        -ldflags "-s -w" \
        -tags nohtmlui \
        -o ./bin/kopia github.com/kopia/kopia

%install
install -Dpm755 -d %{buildroot}%{_bindir}
install -Dpm755 -d %{buildroot}%{_prefix}/share/bash-completion/completions
install -Dpm755 -t %{buildroot}%{_bindir}/ bin/kopia
./bin/kopia --completion-script-bash > %{buildroot}%{_prefix}/share/bash-completion/completions/kopia

%files
%license LICENSE
%{_bindir}/*
%{_prefix}/share/bash-completion/completions/*

%changelog
