#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Sahara and Firehose protocol reference: bkerler/edl, copyright (c) 2018–2024 B. Kerler.
# Upstream source: https://github.com/bkerler/edl/tree/2ce7cf2d8e7767e0d7f1bba9b25905a5095f85c4
#
# 					 GNU GENERAL PUBLIC LICENSE
#                        Version 3, 29 June 2007
#
#  Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>
#  Everyone is permitted to copy and distribute verbatim copies
#  of this license document, but changing it is not allowed.
#
#                             Preamble
#
#   The GNU General Public License is a free, copyleft license for
# software and other kinds of works.
#
#   The licenses for most software and other practical works are designed
# to take away your freedom to share and change the works.  By contrast,
# the GNU General Public License is intended to guarantee your freedom to
# share and change all versions of a program--to make sure it remains free
# software for all its users.  We, the Free Software Foundation, use the
# GNU General Public License for most of our software; it applies also to
# any other work released this way by its authors.  You can apply it to
# your programs, too.
#
#   When we speak of free software, we are referring to freedom, not
# price.  Our General Public Licenses are designed to make sure that you
# have the freedom to distribute copies of free software (and charge for
# them if you wish), that you receive source code or can get it if you
# want it, that you can change the software or use pieces of it in new
# free programs, and that you know you can do these things.
#
#   To protect your rights, we need to prevent others from denying you
# these rights or asking you to surrender the rights.  Therefore, you have
# certain responsibilities if you distribute copies of the software, or if
# you modify it: responsibilities to respect the freedom of others.
#
#   For example, if you distribute copies of such a program, whether
# gratis or for a fee, you must pass on to the recipients the same
# freedoms that you received.  You must make sure that they, too, receive
# or can get the source code.  And you must show them these terms so they
# know their rights.
#
#   Developers that use the GNU GPL protect your rights with two steps:
# (1) assert copyright on the software, and (2) offer you this License
# giving you legal permission to copy, distribute and/or modify it.
#
#   For the developers' and authors' protection, the GPL clearly explains
# that there is no warranty for this free software.  For both users' and
# authors' sake, the GPL requires that modified versions be marked as
# changed, so that their problems will not be attributed erroneously to
# authors of previous versions.
#
#   Some devices are designed to deny users access to install or run
# modified versions of the software inside them, although the manufacturer
# can do so.  This is fundamentally incompatible with the aim of
# protecting users' freedom to change the software.  The systematic
# pattern of such abuse occurs in the area of products for individuals to
# use, which is precisely where it is most unacceptable.  Therefore, we
# have designed this version of the GPL to prohibit the practice for those
# products.  If such problems arise substantially in other domains, we
# stand ready to extend this provision to those domains in future versions
# of the GPL, as needed to protect the freedom of users.
#
#   Finally, every program is threatened constantly by software patents.
# States should not allow patents to restrict development and use of
# software on general-purpose computers, but in those that do, we wish to
# avoid the special danger that patents applied to a free program could
# make it effectively proprietary.  To prevent this, the GPL assures that
# patents cannot be used to render the program non-free.
#
#   The precise terms and conditions for copying, distribution and
# modification follow.
#
#                        TERMS AND CONDITIONS
#
#   0. Definitions.
#
#   "This License" refers to version 3 of the GNU General Public License.
#
#   "Copyright" also means copyright-like laws that apply to other kinds of
# works, such as semiconductor masks.
#
#   "The Program" refers to any copyrightable work licensed under this
# License.  Each licensee is addressed as "you".  "Licensees" and
# "recipients" may be individuals or organizations.
#
#   To "modify" a work means to copy from or adapt all or part of the work
# in a fashion requiring copyright permission, other than the making of an
# exact copy.  The resulting work is called a "modified version" of the
# earlier work or a work "based on" the earlier work.
#
#   A "covered work" means either the unmodified Program or a work based
# on the Program.
#
#   To "propagate" a work means to do anything with it that, without
# permission, would make you directly or secondarily liable for
# infringement under applicable copyright law, except executing it on a
# computer or modifying a private copy.  Propagation includes copying,
# distribution (with or without modification), making available to the
# public, and in some countries other activities as well.
#
#   To "convey" a work means any kind of propagation that enables other
# parties to make or receive copies.  Mere interaction with a user through
# a computer network, with no transfer of a copy, is not conveying.
#
#   An interactive user interface displays "Appropriate Legal Notices"
# to the extent that it includes a convenient and prominently visible
# feature that (1) displays an appropriate copyright notice, and (2)
# tells the user that there is no warranty for the work (except to the
# extent that warranties are provided), that licensees may convey the
# work under this License, and how to view a copy of this License.  If
# the interface presents a list of user commands or options, such as a
# menu, a prominent item in the list meets this criterion.
#
#   1. Source Code.
#
#   The "source code" for a work means the preferred form of the work
# for making modifications to it.  "Object code" means any non-source
# form of a work.
#
#   A "Standard Interface" means an interface that either is an official
# standard defined by a recognized standards body, or, in the case of
# interfaces specified for a particular programming language, one that
# is widely used among developers working in that language.
#
#   The "System Libraries" of an executable work include anything, other
# than the work as a whole, that (a) is included in the normal form of
# packaging a Major Component, but which is not part of that Major
# Component, and (b) serves only to enable use of the work with that
# Major Component, or to implement a Standard Interface for which an
# implementation is available to the public in source code form.  A
# "Major Component", in this context, means a major essential component
# (kernel, window system, and so on) of the specific operating system
# (if any) on which the executable work runs, or a compiler used to
# produce the work, or an object code interpreter used to run it.
#
#   The "Corresponding Source" for a work in object code form means all
# the source code needed to generate, install, and (for an executable
# work) run the object code and to modify the work, including scripts to
# control those activities.  However, it does not include the work's
# System Libraries, or general-purpose tools or generally available free
# programs which are used unmodified in performing those activities but
# which are not part of the work.  For example, Corresponding Source
# includes interface definition files associated with source files for
# the work, and the source code for shared libraries and dynamically
# linked subprograms that the work is specifically designed to require,
# such as by intimate data communication or control flow between those
# subprograms and other parts of the work.
#
#   The Corresponding Source need not include anything that users
# can regenerate automatically from other parts of the Corresponding
# Source.
#
#   The Corresponding Source for a work in source code form is that
# same work.
#
#   2. Basic Permissions.
#
#   All rights granted under this License are granted for the term of
# copyright on the Program, and are irrevocable provided the stated
# conditions are met.  This License explicitly affirms your unlimited
# permission to run the unmodified Program.  The output from running a
# covered work is covered by this License only if the output, given its
# content, constitutes a covered work.  This License acknowledges your
# rights of fair use or other equivalent, as provided by copyright law.
#
#   You may make, run and propagate covered works that you do not
# convey, without conditions so long as your license otherwise remains
# in force.  You may convey covered works to others for the sole purpose
# of having them make modifications exclusively for you, or provide you
# with facilities for running those works, provided that you comply with
# the terms of this License in conveying all material for which you do
# not control copyright.  Those thus making or running the covered works
# for you must do so exclusively on your behalf, under your direction
# and control, on terms that prohibit them from making any copies of
# your copyrighted material outside their relationship with you.
#
#   Conveying under any other circumstances is permitted solely under
# the conditions stated below.  Sublicensing is not allowed; section 10
# makes it unnecessary.
#
#   3. Protecting Users' Legal Rights From Anti-Circumvention Law.
#
#   No covered work shall be deemed part of an effective technological
# measure under any applicable law fulfilling obligations under article
# 11 of the WIPO copyright treaty adopted on 20 December 1996, or
# similar laws prohibiting or restricting circumvention of such
# measures.
#
#   When you convey a covered work, you waive any legal power to forbid
# circumvention of technological measures to the extent such circumvention
# is effected by exercising rights under this License with respect to
# the covered work, and you disclaim any intention to limit operation or
# modification of the work as a means of enforcing, against the work's
# users, your or third parties' legal rights to forbid circumvention of
# technological measures.
#
#   4. Conveying Verbatim Copies.
#
#   You may convey verbatim copies of the Program's source code as you
# receive it, in any medium, provided that you conspicuously and
# appropriately publish on each copy an appropriate copyright notice;
# keep intact all notices stating that this License and any
# non-permissive terms added in accord with section 7 apply to the code;
# keep intact all notices of the absence of any warranty; and give all
# recipients a copy of this License along with the Program.
#
#   You may charge any price or no price for each copy that you convey,
# and you may offer support or warranty protection for a fee.
#
#   5. Conveying Modified Source Versions.
#
#   You may convey a work based on the Program, or the modifications to
# produce it from the Program, in the form of source code under the
# terms of section 4, provided that you also meet all of these conditions:
#
#     a) The work must carry prominent notices stating that you modified
#     it, and giving a relevant date.
#
#     b) The work must carry prominent notices stating that it is
#     released under this License and any conditions added under section
#     7.  This requirement modifies the requirement in section 4 to
#     "keep intact all notices".
#
#     c) You must license the entire work, as a whole, under this
#     License to anyone who comes into possession of a copy.  This
#     License will therefore apply, along with any applicable section 7
#     additional terms, to the whole of the work, and all its parts,
#     regardless of how they are packaged.  This License gives no
#     permission to license the work in any other way, but it does not
#     invalidate such permission if you have separately received it.
#
#     d) If the work has interactive user interfaces, each must display
#     Appropriate Legal Notices; however, if the Program has interactive
#     interfaces that do not display Appropriate Legal Notices, your
#     work need not make them do so.
#
#   A compilation of a covered work with other separate and independent
# works, which are not by their nature extensions of the covered work,
# and which are not combined with it such as to form a larger program,
# in or on a volume of a storage or distribution medium, is called an
# "aggregate" if the compilation and its resulting copyright are not
# used to limit the access or legal rights of the compilation's users
# beyond what the individual works permit.  Inclusion of a covered work
# in an aggregate does not cause this License to apply to the other
# parts of the aggregate.
#
#   6. Conveying Non-Source Forms.
#
#   You may convey a covered work in object code form under the terms
# of sections 4 and 5, provided that you also convey the
# machine-readable Corresponding Source under the terms of this License,
# in one of these ways:
#
#     a) Convey the object code in, or embodied in, a physical product
#     (including a physical distribution medium), accompanied by the
#     Corresponding Source fixed on a durable physical medium
#     customarily used for software interchange.
#
#     b) Convey the object code in, or embodied in, a physical product
#     (including a physical distribution medium), accompanied by a
#     written offer, valid for at least three years and valid for as
#     long as you offer spare parts or customer support for that product
#     model, to give anyone who possesses the object code either (1) a
#     copy of the Corresponding Source for all the software in the
#     product that is covered by this License, on a durable physical
#     medium customarily used for software interchange, for a price no
#     more than your reasonable cost of physically performing this
#     conveying of source, or (2) access to copy the
#     Corresponding Source from a network server at no charge.
#
#     c) Convey individual copies of the object code with a copy of the
#     written offer to provide the Corresponding Source.  This
#     alternative is allowed only occasionally and noncommercially, and
#     only if you received the object code with such an offer, in accord
#     with subsection 6b.
#
#     d) Convey the object code by offering access from a designated
#     place (gratis or for a charge), and offer equivalent access to the
#     Corresponding Source in the same way through the same place at no
#     further charge.  You need not require recipients to copy the
#     Corresponding Source along with the object code.  If the place to
#     copy the object code is a network server, the Corresponding Source
#     may be on a different server (operated by you or a third party)
#     that supports equivalent copying facilities, provided you maintain
#     clear directions next to the object code saying where to find the
#     Corresponding Source.  Regardless of what server hosts the
#     Corresponding Source, you remain obligated to ensure that it is
#     available for as long as needed to satisfy these requirements.
#
#     e) Convey the object code using peer-to-peer transmission, provided
#     you inform other peers where the object code and Corresponding
#     Source of the work are being offered to the general public at no
#     charge under subsection 6d.
#
#   A separable portion of the object code, whose source code is excluded
# from the Corresponding Source as a System Library, need not be
# included in conveying the object code work.
#
#   A "User Product" is either (1) a "consumer product", which means any
# tangible personal property which is normally used for personal, family,
# or household purposes, or (2) anything designed or sold for incorporation
# into a dwelling.  In determining whether a product is a consumer product,
# doubtful cases shall be resolved in favor of coverage.  For a particular
# product received by a particular user, "normally used" refers to a
# typical or common use of that class of product, regardless of the status
# of the particular user or of the way in which the particular user
# actually uses, or expects or is expected to use, the product.  A product
# is a consumer product regardless of whether the product has substantial
# commercial, industrial or non-consumer uses, unless such uses represent
# the only significant mode of use of the product.
#
#   "Installation Information" for a User Product means any methods,
# procedures, authorization keys, or other information required to install
# and execute modified versions of a covered work in that User Product from
# a modified version of its Corresponding Source.  The information must
# suffice to ensure that the continued functioning of the modified object
# code is in no case prevented or interfered with solely because
# modification has been made.
#
#   If you convey an object code work under this section in, or with, or
# specifically for use in, a User Product, and the conveying occurs as
# part of a transaction in which the right of possession and use of the
# User Product is transferred to the recipient in perpetuity or for a
# fixed term (regardless of how the transaction is characterized), the
# Corresponding Source conveyed under this section must be accompanied
# by the Installation Information.  But this requirement does not apply
# if neither you nor any third party retains the ability to install
# modified object code on the User Product (for example, the work has
# been installed in ROM).
#
#   The requirement to provide Installation Information does not include a
# requirement to continue to provide support service, warranty, or updates
# for a work that has been modified or installed by the recipient, or for
# the User Product in which it has been modified or installed.  Access to a
# network may be denied when the modification itself materially and
# adversely affects the operation of the network or violates the rules and
# protocols for communication across the network.
#
#   Corresponding Source conveyed, and Installation Information provided,
# in accord with this section must be in a format that is publicly
# documented (and with an implementation available to the public in
# source code form), and must require no special password or key for
# unpacking, reading or copying.
#
#   7. Additional Terms.
#
#   "Additional permissions" are terms that supplement the terms of this
# License by making exceptions from one or more of its conditions.
# Additional permissions that are applicable to the entire Program shall
# be treated as though they were included in this License, to the extent
# that they are valid under applicable law.  If additional permissions
# apply only to part of the Program, that part may be used separately
# under those permissions, but the entire Program remains governed by
# this License without regard to the additional permissions.
#
#   When you convey a copy of a covered work, you may at your option
# remove any additional permissions from that copy, or from any part of
# it.  (Additional permissions may be written to require their own
# removal in certain cases when you modify the work.)  You may place
# additional permissions on material, added by you to a covered work,
# for which you have or can give appropriate copyright permission.
#
#   Notwithstanding any other provision of this License, for material you
# add to a covered work, you may (if authorized by the copyright holders of
# that material) supplement the terms of this License with terms:
#
#     a) Disclaiming warranty or limiting liability differently from the
#     terms of sections 15 and 16 of this License; or
#
#     b) Requiring preservation of specified reasonable legal notices or
#     author attributions in that material or in the Appropriate Legal
#     Notices displayed by works containing it; or
#
#     c) Prohibiting misrepresentation of the origin of that material, or
#     requiring that modified versions of such material be marked in
#     reasonable ways as different from the original version; or
#
#     d) Limiting the use for publicity purposes of names of licensors or
#     authors of the material; or
#
#     e) Declining to grant rights under trademark law for use of some
#     trade names, trademarks, or service marks; or
#
#     f) Requiring indemnification of licensors and authors of that
#     material by anyone who conveys the material (or modified versions of
#     it) with contractual assumptions of liability to the recipient, for
#     any liability that these contractual assumptions directly impose on
#     those licensors and authors.
#
#   All other non-permissive additional terms are considered "further
# restrictions" within the meaning of section 10.  If the Program as you
# received it, or any part of it, contains a notice stating that it is
# governed by this License along with a term that is a further
# restriction, you may remove that term.  If a license document contains
# a further restriction but permits relicensing or conveying under this
# License, you may add to a covered work material governed by the terms
# of that license document, provided that the further restriction does
# not survive such relicensing or conveying.
#
#   If you add terms to a covered work in accord with this section, you
# must place, in the relevant source files, a statement of the
# additional terms that apply to those files, or a notice indicating
# where to find the applicable terms.
#
#   Additional terms, permissive or non-permissive, may be stated in the
# form of a separately written license, or stated as exceptions;
# the above requirements apply either way.
#
#   8. Termination.
#
#   You may not propagate or modify a covered work except as expressly
# provided under this License.  Any attempt otherwise to propagate or
# modify it is void, and will automatically terminate your rights under
# this License (including any patent licenses granted under the third
# paragraph of section 11).
#
#   However, if you cease all violation of this License, then your
# license from a particular copyright holder is reinstated (a)
# provisionally, unless and until the copyright holder explicitly and
# finally terminates your license, and (b) permanently, if the copyright
# holder fails to notify you of the violation by some reasonable means
# prior to 60 days after the cessation.
#
#   Moreover, your license from a particular copyright holder is
# reinstated permanently if the copyright holder notifies you of the
# violation by some reasonable means, this is the first time you have
# received notice of violation of this License (for any work) from that
# copyright holder, and you cure the violation prior to 30 days after
# your receipt of the notice.
#
#   Termination of your rights under this section does not terminate the
# licenses of parties who have received copies or rights from you under
# this License.  If your rights have been terminated and not permanently
# reinstated, you do not qualify to receive new licenses for the same
# material under section 10.
#
#   9. Acceptance Not Required for Having Copies.
#
#   You are not required to accept this License in order to receive or
# run a copy of the Program.  Ancillary propagation of a covered work
# occurring solely as a consequence of using peer-to-peer transmission
# to receive a copy likewise does not require acceptance.  However,
# nothing other than this License grants you permission to propagate or
# modify any covered work.  These actions infringe copyright if you do
# not accept this License.  Therefore, by modifying or propagating a
# covered work, you indicate your acceptance of this License to do so.
#
#   10. Automatic Licensing of Downstream Recipients.
#
#   Each time you convey a covered work, the recipient automatically
# receives a license from the original licensors, to run, modify and
# propagate that work, subject to this License.  You are not responsible
# for enforcing compliance by third parties with this License.
#
#   An "entity transaction" is a transaction transferring control of an
# organization, or substantially all assets of one, or subdividing an
# organization, or merging organizations.  If propagation of a covered
# work results from an entity transaction, each party to that
# transaction who receives a copy of the work also receives whatever
# licenses to the work the party's predecessor in interest had or could
# give under the previous paragraph, plus a right to possession of the
# Corresponding Source of the work from the predecessor in interest, if
# the predecessor has it or can get it with reasonable efforts.
#
#   You may not impose any further restrictions on the exercise of the
# rights granted or affirmed under this License.  For example, you may
# not impose a license fee, royalty, or other charge for exercise of
# rights granted under this License, and you may not initiate litigation
# (including a cross-claim or counterclaim in a lawsuit) alleging that
# any patent claim is infringed by making, using, selling, offering for
# sale, or importing the Program or any portion of it.
#
#   11. Patents.
#
#   A "contributor" is a copyright holder who authorizes use under this
# License of the Program or a work on which the Program is based.  The
# work thus licensed is called the contributor's "contributor version".
#
#   A contributor's "essential patent claims" are all patent claims
# owned or controlled by the contributor, whether already acquired or
# hereafter acquired, that would be infringed by some manner, permitted
# by this License, of making, using, or selling its contributor version,
# but do not include claims that would be infringed only as a
# consequence of further modification of the contributor version.  For
# purposes of this definition, "control" includes the right to grant
# patent sublicenses in a manner consistent with the requirements of
# this License.
#
#   Each contributor grants you a non-exclusive, worldwide, royalty-free
# patent license under the contributor's essential patent claims, to
# make, use, sell, offer for sale, import and otherwise run, modify and
# propagate the contents of its contributor version.
#
#   In the following three paragraphs, a "patent license" is any express
# agreement or commitment, however denominated, not to enforce a patent
# (such as an express permission to practice a patent or covenant not to
# sue for patent infringement).  To "grant" such a patent license to a
# party means to make such an agreement or commitment not to enforce a
# patent against the party.
#
#   If you convey a covered work, knowingly relying on a patent license,
# and the Corresponding Source of the work is not available for anyone
# to copy, free of charge and under the terms of this License, through a
# publicly available network server or other readily accessible means,
# then you must either (1) cause the Corresponding Source to be so
# available, or (2) arrange to deprive yourself of the benefit of the
# patent license for this particular work, or (3) arrange, in a manner
# consistent with the requirements of this License, to extend the patent
# license to downstream recipients.  "Knowingly relying" means you have
# actual knowledge that, but for the patent license, your conveying the
# covered work in a country, or your recipient's use of the covered work
# in a country, would infringe one or more identifiable patents in that
# country that you have reason to believe are valid.
#
#   If, pursuant to or in connection with a single transaction or
# arrangement, you convey, or propagate by procuring conveyance of, a
# covered work, and grant a patent license to some of the parties
# receiving the covered work authorizing them to use, propagate, modify
# or convey a specific copy of the covered work, then the patent license
# you grant is automatically extended to all recipients of the covered
# work and works based on it.
#
#   A patent license is "discriminatory" if it does not include within
# the scope of its coverage, prohibits the exercise of, or is
# conditioned on the non-exercise of one or more of the rights that are
# specifically granted under this License.  You may not convey a covered
# work if you are a party to an arrangement with a third party that is
# in the business of distributing software, under which you make payment
# to the third party based on the extent of your activity of conveying
# the work, and under which the third party grants, to any of the
# parties who would receive the covered work from you, a discriminatory
# patent license (a) in connection with copies of the covered work
# conveyed by you (or copies made from those copies), or (b) primarily
# for and in connection with specific products or compilations that
# contain the covered work, unless you entered into that arrangement,
# or that patent license was granted, prior to 28 March 2007.
#
#   Nothing in this License shall be construed as excluding or limiting
# any implied license or other defenses to infringement that may
# otherwise be available to you under applicable patent law.
#
#   12. No Surrender of Others' Freedom.
#
#   If conditions are imposed on you (whether by court order, agreement or
# otherwise) that contradict the conditions of this License, they do not
# excuse you from the conditions of this License.  If you cannot convey a
# covered work so as to satisfy simultaneously your obligations under this
# License and any other pertinent obligations, then as a consequence you may
# not convey it at all.  For example, if you agree to terms that obligate you
# to collect a royalty for further conveying from those to whom you convey
# the Program, the only way you could satisfy both those terms and this
# License would be to refrain entirely from conveying the Program.
#
#   13. Use with the GNU Affero General Public License.
#
#   Notwithstanding any other provision of this License, you have
# permission to link or combine any covered work with a work licensed
# under version 3 of the GNU Affero General Public License into a single
# combined work, and to convey the resulting work.  The terms of this
# License will continue to apply to the part which is the covered work,
# but the special requirements of the GNU Affero General Public License,
# section 13, concerning interaction through a network will apply to the
# combination as such.
#
#   14. Revised Versions of this License.
#
#   The Free Software Foundation may publish revised and/or new versions of
# the GNU General Public License from time to time.  Such new versions will
# be similar in spirit to the present version, but may differ in detail to
# address new problems or concerns.
#
#   Each version is given a distinguishing version number.  If the
# Program specifies that a certain numbered version of the GNU General
# Public License "or any later version" applies to it, you have the
# option of following the terms and conditions either of that numbered
# version or of any later version published by the Free Software
# Foundation.  If the Program does not specify a version number of the
# GNU General Public License, you may choose any version ever published
# by the Free Software Foundation.
#
#   If the Program specifies that a proxy can decide which future
# versions of the GNU General Public License can be used, that proxy's
# public statement of acceptance of a version permanently authorizes you
# to choose that version for the Program.
#
#   Later license versions may give you additional or different
# permissions.  However, no additional obligations are imposed on any
# author or copyright holder as a result of your choosing to follow a
# later version.
#
#   15. Disclaimer of Warranty.
#
#   THERE IS NO WARRANTY FOR THE PROGRAM, TO THE EXTENT PERMITTED BY
# APPLICABLE LAW.  EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT
# HOLDERS AND/OR OTHER PARTIES PROVIDE THE PROGRAM "AS IS" WITHOUT WARRANTY
# OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO,
# THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR
# PURPOSE.  THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE PROGRAM
# IS WITH YOU.  SHOULD THE PROGRAM PROVE DEFECTIVE, YOU ASSUME THE COST OF
# ALL NECESSARY SERVICING, REPAIR OR CORRECTION.
#
#   16. Limitation of Liability.
#
#   IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING
# WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MODIFIES AND/OR CONVEYS
# THE PROGRAM AS PERMITTED ABOVE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY
# GENERAL, SPECIAL, INCIDENTAL OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE
# USE OR INABILITY TO USE THE PROGRAM (INCLUDING BUT NOT LIMITED TO LOSS OF
# DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD
# PARTIES OR A FAILURE OF THE PROGRAM TO OPERATE WITH ANY OTHER PROGRAMS),
# EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF
# SUCH DAMAGES.
#
#   17. Interpretation of Sections 15 and 16.
#
#   If the disclaimer of warranty and limitation of liability provided
# above cannot be given local legal effect according to their terms,
# reviewing courts shall apply local law that most closely approximates
# an absolute waiver of all civil liability in connection with the
# Program, unless a warranty or assumption of liability accompanies a
# copy of the Program in return for a fee.
#
#                      END OF TERMS AND CONDITIONS
#
#             How to Apply These Terms to Your New Programs
#
#   If you develop a new program, and you want it to be of the greatest
# possible use to the public, the best way to achieve this is to make it
# free software which everyone can redistribute and change under these terms.
#
#   To do so, attach the following notices to the program.  It is safest
# to attach them to the start of each source file to most effectively
# state the exclusion of warranty; and each file should have at least
# the "copyright" line and a pointer to where the full notice is found.
#
#     <one line to give the program's name and a brief idea of what it does.>
#     Copyright (C) <year>  <name of author>
#
#     This program is free software: you can redistribute it and/or modify
#     it under the terms of the GNU General Public License as published by
#     the Free Software Foundation, either version 3 of the License, or
#     (at your option) any later version.
#
#     This program is distributed in the hope that it will be useful,
#     but WITHOUT ANY WARRANTY; without even the implied warranty of
#     MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#     GNU General Public License for more details.
#
#     You should have received a copy of the GNU General Public License
#     along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# Also add information on how to contact you by electronic and paper mail.
#
#   If the program does terminal interaction, make it output a short
# notice like this when it starts in an interactive mode:
#
#     <program>  Copyright (C) <year>  <name of author>
#     This program comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
#     This is free software, and you are welcome to redistribute it
#     under certain conditions; type `show c' for details.
#
# The hypothetical commands `show w' and `show c' should show the appropriate
# parts of the General Public License.  Of course, your program's commands
# might be different; for a GUI interface, you would use an "about box".
#
#   You should also get your employer (if you work as a programmer) or school,
# if any, to sign a "copyright disclaimer" for the program, if necessary.
# For more information on this, and how to apply and follow the GNU GPL, see
# <https://www.gnu.org/licenses/>.
#
#   The GNU General Public License does not permit incorporating your program
# into proprietary programs.  If your program is a subroutine library, you
# may consider it more useful to permit linking proprietary applications with
# the library.  If this is what you want to do, use the GNU Lesser General
# Public License instead of this License.  But first, please read
# <https://www.gnu.org/licenses/why-not-lgpl.html>.
"""Repair a primary GPT header that points away from intact entries at LBA 2.

The primary header must be at LBA 1. For device access, run this script on the
Windows PC with the Qualcomm 9008 serial driver, pyserial, and a Firehose
programmer that the device accepts. The script backs up and validates the GPT
before writing repaired headers. Use --not-writeback to save repaired images
locally instead.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import struct
import sys
import tempfile
import time
import uuid
import zlib
from xml.etree import ElementTree as ET


REPAIR_REFERENCE = 'https://zhuanlan.zhihu.com/p/1984041980913807755'
UFS_LUNS = range(6)
SECTOR_SIZE = 4096
PROTOCOL_TIMEOUT = 120


class RepairError(Exception):
    pass


def require(condition, message):
    if not condition:
        raise RepairError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def save_json(path, value):
    # Atomic replacement, including flush, so an interrupted run retains evidence.
    temporary = path.with_suffix(path.suffix + '.tmp')
    with temporary.open('w', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)


def save_bytes(path, data):
    with path.open('xb') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def header(data, ss, offset=None):
    offset = ss if offset is None else offset
    require(len(data) >= offset + ss, 'Truncated GPT header sector')
    sector = bytes(data[offset:offset + ss])
    require(sector[:8] == b'EFI PART', 'GPT signature missing; check sector size / LUN')
    revision, size, crc, reserved = struct.unpack_from('<IIII', sector, 8)
    require(revision == 0x10000 and 92 <= size <= ss and reserved == 0,
            'Unsupported or damaged GPT header layout')
    current, alternate, first, last = struct.unpack_from('<QQQQ', sector, 24)
    entries_lba, count, entry_size, entries_crc = struct.unpack_from('<QIII', sector, 72)
    require(0 < count <= 131072 and entry_size >= 128 and entry_size % 128 == 0,
            'Invalid GPT entry geometry')
    require(count * entry_size <= 16 * 1024 * 1024, 'GPT table exceeds 16 MiB bound')
    sectors = (count * entry_size + ss - 1) // ss
    require(2 + sectors <= first <= last < max(current, alternate),
            'GPT usable range overlaps metadata or has invalid bounds')
    require(alternate != current and min(current, alternate) == 1,
            'Invalid GPT header LBA pair')
    require(sector[56:72] != bytes(16), 'Missing GPT disk GUID')
    checked = bytearray(sector[:size])
    struct.pack_into('<I', checked, 16, 0)
    return dict(size=size, crc=crc, header_crc_ok=zlib.crc32(checked) == crc,
                current=current, alternate=alternate, first=first, last=last,
                guid=str(uuid.UUID(bytes_le=sector[56:72])), entries_lba=entries_lba,
                count=count, entry_size=entry_size, entries_crc=entries_crc,
                table_sectors=sectors)


def partitions(table, h):
    require(len(table) == h['count'] * h['entry_size'], 'Incomplete partition array')
    result, guids, names = [], set(), set()
    for index in range(h['count']):
        entry = table[index * h['entry_size']:(index + 1) * h['entry_size']]
        if entry[:16] == bytes(16):
            require(entry == bytes(len(entry)), 'Nonzero data in unused GPT entry')
            continue
        unique = entry[16:32]
        require(unique != bytes(16) and unique not in guids,
                'Missing or duplicate partition GUID')
        guids.add(unique)
        first, last, attrs = struct.unpack_from('<QQQ', entry, 32)
        require(h['first'] <= first <= last <= h['last'],
                f'Entry {index}: partition is outside usable range')
        try:
            name = entry[56:128].decode('utf-16-le').split('\0', 1)[0]
        except UnicodeError as exc:
            raise RepairError(f'Entry {index}: invalid UTF-16 name') from exc
        require(not name or name not in names, 'Duplicate partition name')
        names.add(name)
        result.append(dict(index=index, name=name, first_lba=first, last_lba=last,
                           attributes=attrs, guid=str(uuid.UUID(bytes_le=unique))))
    require(result, 'No partition entries found at LBA 2')
    ordered = sorted(result, key=lambda p: p['first_lba'])
    for a, b in zip(ordered, ordered[1:]):
        require(a['last_lba'] < b['first_lba'], 'Partition ranges overlap')
    return result


def secondary_check(data, table, h, ss):
    """Secondary is a recovery backup / independent witness, never a write target."""
    if data is None:
        return dict(status='not_supplied', matches=False)
    try:
        require(len(data) == (h['table_sectors'] + 1) * ss, 'Secondary dump length invalid')
        other = header(data, ss, len(data) - ss)
        require(other['current'] == h['alternate'] and other['alternate'] == 1,
                'Secondary header addresses disagree')
        start = h['alternate'] - h['table_sectors']
        require(other['entries_lba'] == start, 'Secondary table pointer invalid')
        for field in ('guid', 'first', 'last', 'count', 'entry_size'):
            require(other[field] == h[field], f'Secondary {field} differs')
        other_table = data[:h['count'] * h['entry_size']]
        require(other['header_crc_ok'], 'Secondary header CRC invalid')
        require(zlib.crc32(other_table) == other['entries_crc'], 'Secondary array CRC invalid')
        require(other_table == table, 'Primary LBA2 entries differ from valid secondary')
        return dict(status='valid_matching', matches=True)
    except RepairError as exc:
        return dict(status=str(exc), matches=False)


def repair(primary, ss, secondary=None):
    primary = bytes(primary)
    secondary = bytes(secondary) if secondary is not None else None
    h = header(primary, ss)
    require(h['current'] == 1, 'Primary header is not at LBA1')
    require(len(primary) % ss == 0, 'Primary image is not sector aligned')
    needed = (2 + h['table_sectors']) * ss
    require(len(primary) >= needed, f'Need at least {needed} bytes to include full LBA2 table')
    require(len(primary) <= h['first'] * ss, 'Primary dump includes partition contents')
    require(primary[510:512] == b'\x55\xaa', 'Protective MBR signature missing')
    require(any(primary[446 + i * 16 + 4] == 0xee for i in range(4)),
            'Protective MBR partition type missing')
    table = primary[2 * ss:2 * ss + h['count'] * h['entry_size']]
    entries = partitions(table, h)
    secondary_result = secondary_check(secondary, table, h, ss)
    table_crc = zlib.crc32(table)
    require(table_crc == h['entries_crc'] or secondary_result['matches'],
            'LBA2 array is not authenticated by stored CRC or valid matching secondary; refusing')
    # A healthy secondary with a different table is a conflicting authority.
    require(secondary_result['status'] != 'Primary LBA2 entries differ from valid secondary',
            'Valid secondary GPT conflicts with LBA2 entries; manual diagnosis required')
    output = bytearray(primary)
    struct.pack_into('<Q', output, ss + 72, 2)
    struct.pack_into('<I', output, ss + 88, table_crc)
    struct.pack_into('<I', output, ss + 16, 0)
    crc = zlib.crc32(output[ss:ss + h['size']])
    struct.pack_into('<I', output, ss + 16, crc)
    fixed = bytes(output)
    checked = header(fixed, ss)
    require(checked['header_crc_ok'] and checked['entries_lba'] == 2,
            'Generated header failed verification')
    changed = [i for i, (a, b) in enumerate(zip(primary, fixed)) if a != b]
    allowed = set(range(ss + 16, ss + 20)) | set(range(ss + 72, ss + 80)) | set(range(ss + 88, ss + 92))
    require(set(changed) <= allowed, 'Generated patch changed bytes outside GPT pointer/CRCs')
    return fixed, dict(before=h, after=checked, partitions=entries,
                       secondary=secondary_result, changed_offsets=changed,
                       original_sha256=sha(primary), repaired_sha256=sha(fixed),
                       action='repair_primary_header' if changed else 'already_valid')


class Firehose:
    """One persistent COM session; only pyserial is required for device access."""

    def __init__(self, args, directory):
        self.directory = directory
        self.writeback = not args.not_writeback
        self.loader = None
        self.loader_sha256 = None
        if not args.no_firehose:
            self.loader = args.firehose.expanduser().resolve()
            require(self.loader.is_file(), f'Programmer not found: {self.loader}')
            self.image = self.loader.read_bytes()
            require(self.image[:4] == b'\x7fELF', 'Programmer is not an ELF file')
            self.loader_sha256 = sha(self.image)
        try:
            import serial
            from serial.tools import list_ports
        except ImportError as exc:
            raise RepairError('Device access needs pyserial: python -m pip install pyserial') from exc
        ports = [p.device for p in list_ports.comports() if p.vid == 0x05c6 and p.pid == 0x9008]
        require(len(ports) == 1, f'Expected exactly one Qualcomm 9008 port, got {ports}')
        self.port = ports[0]
        self.buffer = bytearray()
        self.max_payload = 1024 * 1024
        self.trace = (directory / 'protocol.jsonl').open('x', encoding='utf-8')
        self.serial = None
        try:
            self.serial = serial.Serial(self.port, baudrate=115200, timeout=0.25,
                                        write_timeout=PROTOCOL_TIMEOUT)
            if self.loader is not None:
                # Protocol state-machine reset, distinct from RESET_REQ (7),
                # which may reboot the device. This never programs storage.
                self.log('sahara_state_machine_reset')
                self.send(struct.pack('<II', 0x13, 8))
                self.upload()
            self.configure()
        except BaseException:
            self.close()
            raise

    def close(self):
        if self.serial is not None:
            self.serial.close()
        self.trace.close()

    def log(self, event, **fields):
        self.trace.write(json.dumps(dict(time=time.time(), event=event, **fields)) + '\n')
        self.trace.flush()

    def deadline(self):
        return time.monotonic() + PROTOCOL_TIMEOUT

    def send(self, data):
        end = self.deadline()
        offset = 0
        while offset < len(data):
            require(time.monotonic() < end, 'Serial write timeout')
            sent = self.serial.write(data[offset:offset + 1024 * 1024])
            require(sent is not None and sent > 0, 'Serial write made no progress')
            offset += sent

    def receive(self, end):
        require(time.monotonic() < end, 'Serial response timeout')
        self.buffer.extend(self.serial.read(max(1, min(self.serial.in_waiting, 1024 * 1024))))

    def exact(self, length, end):
        require(0 <= length <= 32 * 1024 * 1024, 'Raw receive size exceeds bound')
        while len(self.buffer) < length:
            self.receive(end)
        result = bytes(self.buffer[:length])
        del self.buffer[:length]
        return result

    def packet(self, end):
        prefix = self.exact(8, end)
        command, length = struct.unpack('<II', prefix)
        require(8 <= length <= 65536, f'Invalid Sahara packet length {length}')
        data = prefix + self.exact(length - 8, end)
        self.log('sahara_rx', command=command, length=length, packet_hex=data.hex())
        return command, data

    def upload(self):
        print(f'Sahara: waiting for HELLO on {self.port}', flush=True)
        try:
            command, data = self.packet(min(self.deadline(), time.monotonic() + 2))
        except RepairError as exc:
            if str(exc) != 'Serial response timeout' or self.buffer:
                raise
            # Opening a Windows COM port purges the greeting already sent by
            # the ROM. Reply to its pending greeting using Sahara v2 image mode.
            # SWITCH_MODE is invalid while the ROM awaits this HELLO_RESP.
            print('Sahara: replying to pending greeting', flush=True)
            self.log('sahara_pending_hello', version=2, mode=0)
            command, data = None, None
        if command is not None:
            require(command == 1 and len(data) == 48,
                    'Expected Sahara HELLO. If Firehose is already running, use --no-firehose')
            version, minimum, _packet_size, mode = struct.unpack_from('<IIII', data, 8)
            require(minimum <= 2 <= version, f'Unsupported Sahara version {version}/{minimum}')
            require(mode == 0, f'Sahara is in mode {mode}, not image transfer mode')
        # HELLO_RESP: version, supported version, status, mode, six reserved words.
        self.send(struct.pack('<12I', 2, 48, 2, 1, 0, 0, *([0] * 6)))
        requests = 0
        transferred = 0
        image_id = None
        while True:
            command, data = self.packet(self.deadline())
            if command in (3, 0x12):
                require(len(data) == (20 if command == 3 else 32), 'Malformed Sahara READ_DATA')
                requested_id, offset, length = struct.unpack_from('<III' if command == 3 else '<QQQ', data, 8)
                require(image_id in (None, requested_id), 'Sahara requested multiple image IDs')
                image_id = requested_id
                require(0 < length <= 16 * 1024 * 1024 and offset + length <= len(self.image),
                        f'Sahara request outside programmer: offset={offset}, length={length}')
                requests += 1
                transferred += length
                require(requests <= 100000 and transferred <= 64 * len(self.image),
                        'Excessive Sahara image requests')
                self.log('sahara_image', image_id=image_id, offset=offset, length=length)
                self.send(self.image[offset:offset + length])
            elif command == 4:
                require(len(data) == 16, 'Malformed Sahara END_IMAGE_TX')
                ended_id, status = struct.unpack_from('<II', data, 8)
                require(status == 0, f'Sahara rejected programmer: status=0x{status:x}')
                require(requests > 0 and ended_id == image_id, 'Unexpected Sahara image completion')
                self.send(struct.pack('<II', 5, 8))
                command, done = self.packet(self.deadline())
                require(command == 6 and len(done) == 12, 'Missing Sahara DONE response')
                done_status = struct.unpack_from('<I', done, 8)[0]
                require(done_status in (0, 1), f'Unexpected Sahara DONE status {done_status}')
                self.log('sahara_complete', requests=requests, transferred=transferred,
                         programmer_sha256=self.loader_sha256, done_status=done_status)
                print(f'Sahara: programmer accepted ({transferred} bytes requested)', flush=True)
                return
            else:
                raise RepairError(f'Unexpected Sahara command 0x{command:x}')

    def xml(self, end):
        """Consume exactly one XML document; retain coalesced raw data untouched."""
        while True:
            # Padding belongs to XML framing only, never to raw reads.
            while self.buffer and self.buffer[0] in b'\x00\r\n\t ':
                del self.buffer[0]
            last = self.buffer.find(b'</data>')
            if last >= 0:
                last += len(b'</data>')
                document = bytes(self.buffer[:last])
                del self.buffer[:last]
                self.log('xml_rx', xml=document.decode('utf-8', errors='replace'))
                try:
                    root = ET.fromstring(document)
                except ET.ParseError as exc:
                    raise RepairError(f'Malformed Firehose XML: {document[:256]!r}') from exc
                require(root.tag == 'data', 'Unexpected Firehose XML root')
                return root
            require(len(self.buffer) <= 1024 * 1024, 'Firehose XML exceeds 1 MiB bound')
            self.receive(end)

    def response(self, end):
        for _ in range(10000):
            root = self.xml(end)
            responses = root.findall('response')
            require(len(responses) <= 1, 'Multiple Firehose responses in a document')
            if responses:
                return dict(responses[0].attrib)
        raise RepairError('Excessive Firehose log documents without response')

    def command(self, tag, **attributes):
        root = ET.Element('data')
        ET.SubElement(root, tag, {k: str(v) for k, v in attributes.items()})
        payload = b'<?xml version="1.0" encoding="UTF-8" ?>' + ET.tostring(root)
        self.log('xml_tx', xml=payload.decode())
        self.send(payload)
        return self.response(self.deadline())

    @staticmethod
    def ack(response, raw):
        require(response.get('value') == 'ACK', f'Firehose NAK / invalid ACK: {response}')
        mode = response.get('rawmode', 'false').lower()
        require(mode == ('true' if raw else 'false'), f'Unexpected Firehose raw mode: {response}')

    def configure(self):
        for _ in range(3):
            response = self.command('configure', MemoryName='ufs', Verbose=0,
                                    MaxPayloadSizeToTargetInBytes=self.max_payload,
                                    MaxDigestTableSizeInBytes=2048, ZlpAwareHost=1,
                                    SkipStorageInit=0, SkipWrite=0, AlwaysValidate=0)
            supported = response.get('MaxPayloadSizeToTargetInBytesSupported')
            if response.get('value') == 'NAK' and supported:
                try:
                    proposed = int(supported)
                except ValueError as exc:
                    raise RepairError(f'Invalid payload size: {supported}') from exc
                require(SECTOR_SIZE <= proposed < self.max_payload,
                        f'Invalid/repeated Firehose payload negotiation: {response}')
                self.max_payload = proposed
                continue
            self.ack(response, raw=False)
            print(f'Firehose: UFS configured on {self.port}', flush=True)
            return
        raise RepairError('Firehose configure negotiation failed')

    def attributes(self, lun, start, sectors):
        require(0 <= lun <= 7 and start >= 0 and sectors > 0, 'Invalid raw sector request')
        return dict(SECTOR_SIZE_IN_BYTES=SECTOR_SIZE,
                    num_partition_sectors=sectors, physical_partition_number=lun,
                    start_sector=start)

    def read(self, lun, start, sectors, label):
        path = self.directory / f'lun{lun}-{label}.bin'
        require(not path.exists(), f'Refusing to overwrite backup: {path}')
        print(f'LUN{lun}: read LBA {start}, {sectors} sectors ({label})', flush=True)
        response = self.command('read', **self.attributes(lun, start, sectors))
        self.ack(response, raw=True)
        data = self.exact(sectors * SECTOR_SIZE, self.deadline())
        # Save received bytes even when the terminal ACK is missing or negative.
        save_bytes(path, data)
        self.ack(self.response(self.deadline()), raw=False)
        self.log('read_verified', lun=lun, start=start, sectors=sectors,
                 sha256=sha(data), filename=str(path))
        return data

    def write(self, lun, data):
        require(self.writeback, 'Storage writes are disabled by --not-writeback')
        require(len(data) == SECTOR_SIZE and data[:8] == b'EFI PART',
                'Only one primary GPT header sector may be written')
        if self.loader is not None:
            require(sha(self.loader.read_bytes()) == self.loader_sha256, 'Programmer changed during run')
        print(f'LUN{lun}: program LBA1 header', flush=True)
        response = self.command('program', **self.attributes(lun, 1, 1))
        self.ack(response, raw=True)
        self.log('program_started', lun=lun, start=1, sha256=sha(data))
        for offset in range(0, len(data), self.max_payload):
            self.send(data[offset:offset + self.max_payload])
        self.ack(self.response(self.deadline()), raw=False)
        self.log('program_ack', lun=lun, start=1)


def capture(transport, lun, ss):
    initial = transport.read(lun, 0, 2, 'probe')
    h = header(initial, ss)
    require(h['current'] == 1, 'Primary current LBA is not 1')
    count = max(6, 2 + h['table_sectors'])
    require(count <= h['first'], 'Six-sector / full table dump would overlap partition data')
    primary = transport.read(lun, 0, count, 'original')
    require(primary[:2 * ss] == initial, 'GPT changed between probe and backup')
    # Preserve the standard secondary region even if its header is corrupted.
    secondary = transport.read(lun, h['alternate'] - h['table_sectors'],
                               h['table_sectors'] + 1, 'secondary-original')
    return primary, secondary


def prepare(directory, lun, primary, secondary, ss):
    fixed, report = repair(primary, ss, secondary)
    report.update(lun=lun, primary_sectors=len(primary) // ss,
                  secondary_sha256=sha(secondary) if secondary is not None else None)
    save_json(directory / f'lun{lun}-report.json', report)
    print(f'LUN{lun}: EntryLBA {report["before"]["entries_lba"]} -> 2; '
          f'{len(report["partitions"])} partitions; {report["action"]}; '
          f'secondary: {report["secondary"]["status"]}', flush=True)
    return primary, secondary, fixed, report


def workflow(args):
    backup_root = args.backup.expanduser().resolve()
    backup_root.mkdir(parents=True, exist_ok=True)
    run_prefix = time.strftime('%Y%m%d-%H%M%S-')
    directory = Path(tempfile.mkdtemp(prefix=run_prefix, dir=backup_root))
    print(f'GPT backups and reports: {directory}', flush=True)
    journal = dict(status='preparing', execute=not args.not_writeback, sector_size=SECTOR_SIZE,
                   source=REPAIR_REFERENCE, luns=[])
    save_json(directory / 'run.json', journal)
    transport = None
    try:
        transport = Firehose(args, directory)
        journal.update(port=transport.port, reused_firehose=args.no_firehose)
        if transport.loader is not None:
            journal.update(programmer=str(transport.loader),
                           programmer_sha256=transport.loader_sha256)
        prepared = {}
        # Prepare and validate every LUN before issuing any write.
        for lun in UFS_LUNS:
            primary, secondary = capture(transport, lun, SECTOR_SIZE)
            prepared[lun] = prepare(directory, lun, primary, secondary, SECTOR_SIZE)
            journal['luns'].append(prepared[lun][3])
            save_json(directory / 'run.json', journal)

        if args.not_writeback:
            fixed_directory = Path('fixed').resolve() / directory.name
            fixed_directory.mkdir(parents=True, exist_ok=True)
            for lun, (_, _, fixed, _) in prepared.items():
                save_bytes(fixed_directory / f'lun{lun}-repaired.bin', fixed)
                save_bytes(fixed_directory / f'lun{lun}-header-repaired.bin', fixed[SECTOR_SIZE:2 * SECTOR_SIZE])
            journal.update(status='dry_run_verified', fixed_directory=str(fixed_directory))
            save_json(directory / 'run.json', journal)
            print(f'Fixed GPT images saved to {fixed_directory}')
            return directory

        # Recheck every primary and secondary before the first write.
        for lun, (primary, secondary, _, report) in prepared.items():
            actual = transport.read(lun, 0, report['primary_sectors'], 'preflight')
            require(actual == primary, f'LUN{lun} GPT changed since backup; refusing all writes')
            h = report['before']
            actual_secondary = transport.read(lun, h['alternate'] - h['table_sectors'],
                                              h['table_sectors'] + 1, 'secondary-preflight')
            require(actual_secondary == secondary, f'LUN{lun} secondary GPT changed; refusing')
        journal['status'] = 'writing'
        save_json(directory / 'run.json', journal)
        for lun, (primary, secondary, fixed, report) in prepared.items():
            if not report['changed_offsets']:
                continue
            current = transport.read(lun, 0, report['primary_sectors'], 'before-write')
            require(current == primary, f'LUN{lun} changed immediately before write')
            report['write_status'] = 'started'
            save_json(directory / 'run.json', journal)
            # All actual changes are in LBA1. Preserve LBA0, all entry sectors,
            # partition contents and the secondary GPT byte for byte.
            transport.write(lun, fixed[SECTOR_SIZE:2 * SECTOR_SIZE])
            readback = transport.read(lun, 0, report['primary_sectors'], 'readback')
            require(readback == fixed, f'LUN{lun}: WRITE READBACK MISMATCH; stop and retain backups')
            verified, check = repair(readback, SECTOR_SIZE, secondary)
            require(verified == readback and not check['changed_offsets'],
                    f'LUN{lun}: written GPT failed independent revalidation')
            h = report['before']
            actual_secondary = transport.read(lun, h['alternate'] - h['table_sectors'],
                                              h['table_sectors'] + 1, 'secondary-readback')
            require(actual_secondary == secondary, f'LUN{lun}: secondary changed unexpectedly')
            report['write_status'] = 'readback_verified'
            save_json(directory / 'run.json', journal)
        journal['status'] = 'complete_readback_verified'
        save_json(directory / 'run.json', journal)
        print(f'GPT readback verified. Backups and reports saved to {directory}')
        return directory
    except BaseException as exc:
        journal.update(status='failed', error=str(exc))
        save_json(directory / 'run.json', journal)
        raise
    finally:
        if transport is not None:
            transport.close()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('--firehose', type=Path, metavar='PATH',
                        help='Path to the device Firehose programmer ELF')
    parser.add_argument('--no-firehose', action='store_true',
                        help='Reuse a Firehose programmer already running on the device')
    parser.add_argument('--backup', type=Path, metavar='PATH', default=Path('backup'),
                        help='Store original GPT backups under PATH (default: ./backup/)')
    parser.add_argument('--not-writeback', action='store_true',
                        help='Save repaired GPT images under ./fixed/ without writing to the device')
    args = parser.parse_args(argv)
    if args.firehose is None and not args.no_firehose:
        parser.error('--firehose PATH is required unless Firehose is already running (--no-firehose)')
    try:
        workflow(args)
    except (RepairError, OSError, KeyboardInterrupt) as exc:
        print(f'STOPPED: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
